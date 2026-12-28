
/* ===== NOVYK Vídeos: início (acrescentado em 27/12/2026; apagar até o fim desfaz) ===== */
const NVV_BASE = 'https://raw.githubusercontent.com/forward0803265-cmyk/novyk-videos/main/';

/** Lê a fila de vídeos publicada no repositório. */
function nvv_fila() {
	$r = wp_remote_get( NVV_BASE . 'fila.json?t=' . time(), array( 'timeout' => 20 ) );
	if ( is_wp_error( $r ) ) {
		return $r;
	}
	$j = json_decode( wp_remote_retrieve_body( $r ), true );
	if ( 200 !== (int) wp_remote_retrieve_response_code( $r ) || ! is_array( $j ) ) {
		return new WP_Error( 'nvv', 'Não consegui ler a fila de vídeos.' );
	}
	return array_values( array_filter( $j, function ( $v ) {
		return is_array( $v ) && preg_match( '/^[a-z0-9-]{3,80}$/', (string) ( $v['id'] ?? '' ) )
			&& preg_match( '#^videos/[a-z0-9-]+\.mp4$#', (string) ( $v['arquivo'] ?? '' ) )
			&& ! empty( $v['titulo'] ) && strtotime( (string) ( $v['quando'] ?? '' ) );
	} ) );
}

/** Acha os canais do YouTube, do Instagram e do TikTok no Buffer. */
function nvv_canais() {
	$d = nvig_api( '{ account { organizations { id } } }' );
	if ( is_wp_error( $d ) ) {
		return $d;
	}
	foreach ( (array) ( $d['account']['organizations'] ?? array() ) as $o ) {
		$c = nvig_api( '{ channels(input: { organizationId: ' . nvig_s( $o['id'] ) . ' }) { id name service type } }' );
		if ( is_wp_error( $c ) ) {
			return $c;
		}
		$s = array( 'org' => $o['id'] );
		foreach ( (array) ( $c['channels'] ?? array() ) as $k ) {
			if ( in_array( $k['service'], array( 'youtube', 'instagram', 'tiktok' ), true ) ) {
				$s[ $k['service'] ] = $k['id'];
			}
		}
		if ( isset( $s['youtube'] ) || isset( $s['instagram'] ) || isset( $s['tiktok'] ) ) {
			return $s;
		}
	}
	return new WP_Error( 'nvv', 'Não achei os canais no Buffer.' );
}

/** Baixa o vídeo do repositório e entrega ao Buffer. Devolve o id do arquivo lá. */
function nvv_subir( $arquivo, $org ) {
	require_once ABSPATH . 'wp-admin/includes/file.php';
	$tmp = download_url( NVV_BASE . $arquivo, 180 );
	if ( is_wp_error( $tmp ) ) {
		return $tmp;
	}
	$b = filesize( $tmp ) <= 90 * MB_IN_BYTES ? file_get_contents( $tmp ) : false; // phpcs:ignore
	wp_delete_file( $tmp );
	if ( ! $b ) {
		return new WP_Error( 'nvv', 'O vídeo está vazio ou passa de 90 MB.' );
	}
	$r = wp_remote_post( 'https://uploads.buffer.com/uploads', array(
		'timeout' => 240,
		'headers' => array(
			'Authorization'   => 'Bearer ' . get_option( 'nvig_chave', '' ),
			'Tus-Resumable'   => '1.0.0',
			'Content-Type'    => 'application/offset+octet-stream',
			'Upload-Length'   => (string) strlen( $b ),
			'Upload-Metadata' => 'filename ' . base64_encode( basename( $arquivo ) ) . ',organizationId ' . base64_encode( $org ), // phpcs:ignore
		),
		'body'    => $b,
	) );
	unset( $b );
	if ( is_wp_error( $r ) ) {
		return $r;
	}
	$j = json_decode( wp_remote_retrieve_body( $r ), true );
	if ( 201 !== (int) wp_remote_retrieve_response_code( $r ) || empty( $j['id'] ) ) {
		return new WP_Error( 'nvv', 'O Buffer não aceitou o vídeo (código ' . (int) wp_remote_retrieve_response_code( $r ) . ').' );
	}
	return $j['id'];
}

/** Cria o post de um canal no Buffer. */
function nvv_postar( $v, $servico, $canal, $asset ) {
	if ( 'youtube' === $servico ) {
		$texto = (string) ( $v['descricao'] ?? '' );
		$tipo  = 'regularVideo' === ( $v['formato'] ?? '' ) ? 'regularVideo' : 'short';
		$meta  = 'youtube: { title: ' . nvig_s( mb_substr( $v['titulo'], 0, 100 ) ) . ', type: ' . $tipo
			. ', categoryId: "28", privacy: public, madeForKids: false, isAiGenerated: true }';
	} elseif ( 'tiktok' === $servico ) {
		$texto = (string) ( $v['legenda_tiktok'] ?? $v['legenda_reels'] ?? $v['titulo'] );
		$meta  = 'tiktok: { isAiGenerated: true, isBrandOrganic: true }';
	} else {
		$texto = (string) ( $v['legenda_reels'] ?? $v['titulo'] );
		$meta  = 'instagram: { type: reel, shouldShareToFeed: true, isAiGenerated: true }';
	}
	$capa   = 'instagram' === $servico ? ', metadata: { thumbnailOffset: ' . (int) ( $v['capa_ms'] ?? 3000 ) . ' }' : '';
	$quando = max( strtotime( $v['quando'] ), time() + 300 );
	$d      = nvig_api( 'mutation { createPost(input: { text: ' . nvig_s( $texto ) . ', channelId: ' . nvig_s( $canal )
		. ', schedulingType: automatic, mode: customScheduled, dueAt: ' . nvig_s( gmdate( 'Y-m-d\TH:i:s.000\Z', $quando ) )
		. ', assets: [{ video: { id: ' . nvig_s( $asset ) . $capa . ' } }], metadata: { ' . $meta . ' } })'
		. ' { ... on PostActionSuccess { post { id dueAt } } ... on MutationError { message } } }' );
	if ( is_wp_error( $d ) ) {
		return $d;
	}
	if ( empty( $d['createPost']['post']['id'] ) ) {
		return new WP_Error( 'nvv', 'Buffer: ' . ( $d['createPost']['message'] ?? 'não criou o post.' ) );
	}
	return $d['createPost']['post']['id'];
}

/** Roda junto com a fila do Instagram: envia os vídeos das próximas 24 horas e confere os já enviados. */
function nvv_rodar() {
	if ( '' === (string) get_option( 'nvig_chave', '' ) || get_transient( 'nvv_trava' ) ) {
		return;
	}
	set_transient( 'nvv_trava', 1, 15 * MINUTE_IN_SECONDS );
	wp_raise_memory_limit( 'admin' );
	if ( function_exists( 'set_time_limit' ) ) {
		@set_time_limit( 600 ); // phpcs:ignore
	}
	$est  = (array) get_option( 'nvv_estado', array() );
	$fila = nvv_fila();
	update_option( 'nvv_erro', is_wp_error( $fila ) ? $fila->get_error_message() : '', false );
	$can = null;
	foreach ( is_wp_error( $fila ) ? array() : $fila as $v ) {
		$q = strtotime( $v['quando'] );
		if ( $q > time() + DAY_IN_SECONDS || $q < time() - 3 * DAY_IN_SECONDS ) {
			continue;
		}
		if ( ! empty( $v['enviar_apos'] ) && time() < (int) strtotime( $v['enviar_apos'] ) ) {
			continue; // Espera o limite diário do YouTube zerar antes de enviar.
		}
		$asset = '';
		foreach ( array( 'youtube', 'instagram', 'tiktok' ) as $s ) {
			$e = $est[ $v['id'] ][ $s ] ?? array( 'tent' => 0 );
			if ( ! empty( $e['post'] ) || $e['tent'] >= 3 || ! in_array( $s, (array) ( $v['canais'] ?? array( 'youtube', 'instagram' ) ), true ) ) {
				continue;
			}
			$can = $can ? $can : nvv_canais();
			if ( is_wp_error( $can ) ) {
				update_option( 'nvv_erro', $can->get_error_message(), false );
				break 2;
			}
			if ( empty( $can[ $s ] ) ) { // Canal ainda não ligado: avisa e tenta de novo na próxima hora, sem gastar tentativa.
				$e['erro']               = 'Canal não ligado no Buffer.';
				$est[ $v['id'] ][ $s ] = $e;
				continue;
			}
			++$e['tent'];
			$est[ $v['id'] ][ $s ] = $e; // Conta a tentativa antes, para nunca repetir sem limite.
			update_option( 'nvv_estado', $est, false );
			$r = empty( $can[ $s ] ) ? new WP_Error( 'nvv', 'Canal não ligado no Buffer.' ) : true;
			if ( true === $r && ! $asset ) {
				$r = nvv_subir( $v['arquivo'], $can['org'] );
				if ( ! is_wp_error( $r ) ) {
					$asset = $r;
				}
			}
			if ( ! is_wp_error( $r ) ) {
				$r = nvv_postar( $v, $s, $can[ $s ], $asset );
			}
			if ( is_wp_error( $r ) ) {
				$e['erro'] = $r->get_error_message();
			} else {
				$e['post'] = $r;
				$e['erro'] = '';
			}
			$est[ $v['id'] ][ $s ] = $e;
			update_option( 'nvv_estado', $est, false );
		}
	}
	foreach ( $est as $id => $ss ) {
		foreach ( $ss as $s => $e ) {
			if ( empty( $e['post'] ) || 'sent' === ( $e['situacao'] ?? '' ) ) {
				continue;
			}
			$d = nvig_api( '{ post(input: { id: ' . nvig_s( $e['post'] ) . ' }) { status externalLink error { message } } }' );
			if ( ! is_wp_error( $d ) && ! empty( $d['post'] ) ) {
				$est[ $id ][ $s ]['situacao'] = $d['post']['status'];
				$est[ $id ][ $s ]['link']     = (string) ( $d['post']['externalLink'] ?? '' );
				$est[ $id ][ $s ]['erro']     = (string) ( $d['post']['error']['message'] ?? '' );
			}
		}
	}
	update_option( 'nvv_estado', $est, false );
	delete_transient( 'nvv_trava' );
}
add_action( 'nvig_rodar', 'nvv_rodar', 20 );

add_action( 'admin_menu', function () {
	add_submenu_page( 'edit.php?post_type=novyk_ig', 'Vídeos', 'Vídeos', 'manage_options', 'nvv', 'nvv_tela' );
} );

function nvv_tela() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	if ( isset( $_POST['nvv_acao'] ) && check_admin_referer( 'nvv' ) ) {
		nvv_rodar();
	}
	$fila = nvv_fila();
	$est  = (array) get_option( 'nvv_estado', array() );
	echo '<div class="wrap"><h1>Vídeos da NOVYK</h1><p>O site confere a fila de hora em hora e envia cada vídeo ao YouTube, ao Reels e ao TikTok pelo Buffer.</p>';
	if ( get_option( 'nvv_erro' ) ) {
		echo '<div class="notice notice-error"><p>' . esc_html( get_option( 'nvv_erro' ) ) . '</p></div>';
	}
	echo '<table class="widefat striped"><thead><tr><th>Vídeo</th><th>Data</th><th>YouTube</th><th>Instagram</th><th>TikTok</th></tr></thead><tbody>';
	foreach ( is_wp_error( $fila ) ? array() : $fila as $v ) {
		echo '<tr><td>' . esc_html( $v['titulo'] ) . '</td><td>' . esc_html( wp_date( 'd/m/Y H:i', strtotime( $v['quando'] ) ) ) . '</td>';
		foreach ( array( 'youtube', 'instagram', 'tiktok' ) as $s ) {
			if ( ! in_array( $s, (array) ( $v['canais'] ?? array( 'youtube', 'instagram' ) ), true ) ) {
				echo '<td>-</td>';
				continue;
			}
			$e = $est[ $v['id'] ][ $s ] ?? array();
			$t = ! empty( $e['erro'] ) ? 'Erro: ' . $e['erro'] : ( 'sent' === ( $e['situacao'] ?? '' ) ? 'Publicado' : ( empty( $e['post'] ) ? 'Aguardando' : 'Agendado no Buffer' ) );
			echo '<td>' . esc_html( $t ) . ( empty( $e['link'] ) ? '' : ' <a href="' . esc_url( $e['link'] ) . '" target="_blank" rel="noopener">ver</a>' ) . '</td>';
		}
		echo '</tr>';
	}
	echo '</tbody></table><form method="post" style="margin-top:16px">';
	wp_nonce_field( 'nvv' );
	echo '<button class="button button-primary" name="nvv_acao" value="rodar">Conferir a fila agora</button></form></div>';
}
/* ===== NOVYK Vídeos: fim ===== */
