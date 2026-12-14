# Gera o index.html do EMKT "O que fazer entre o Natal e o Réveillon?" (14/12/2026), a partir do briefing-original.txt.
# v03 (14/12): fundo branco e formas arredondadas (v02 azul-noite com molduras douradas = 'quadrado demais').
# Guirlanda no topo e abrindo o rodapé, luzinhas piscando acima do hero, fogos dourado/ciano/azul como divisor.
# Hero = GIF do Papai Noel na piscina de ondas (vídeo Kling 2.5 -> _gif/make_gif.py). Enfeites: _gif/make_deco.py.
# Uso: python build_html.py [url_base_dos_assets]   (sem argumento: caminhos relativos "assets/")
import sys, os
BASE = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else 'assets/'
HERE = os.path.dirname(os.path.abspath(__file__))

FF = "'Red Hat Display',Arial,Helvetica,sans-serif"
AZUL, CIANO, AMARELO = '#2A3A76', '#00A5E5', '#FEEC00'
NOITE, NOITE2, OURO, TXT = '#FFFFFF', '#F3F7FC', '#E8C36A', '#3D4660'
UTM = 'utm_source=rdstation&amp;utm_medium=email&amp;utm_campaign=natal_reveillon_o_que_fazer_dez&amp;utm_content='
HOTEL = 'https://book.omnibees.com/hotel/8164?lang=pt-BR&amp;currencyId=16&amp;version=4&amp;' + UTM
WHATS = ('https://api.whatsapp.com/send/?phone=551150313000&amp;text=Oi%2C%20vim%20pelo%20e-mail%20de%20Natal%20e%20'
         'R%C3%A9veillon%20e%20quero%20reservar&amp;type=phone_number&amp;app_absent=0')
SITE = 'https://valesuico.com.br/?' + UTM

def botao(txt, url, primario, cls='btn-column', w=238):
    ls = '0.4px' if len(txt) > 26 else '1.2px'
    fs = '11px' if len(txt) > 26 else '12px'
    if primario:
        bg, cor, borda = AMARELO, AZUL, AMARELO
    else:
        bg, cor, borda = AZUL, '#FFFFFF', AZUL
    return f'''<td class="{cls}" width="{w}" valign="top" style="width:{w}px;padding:0;">
                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
                    <td align="center" bgcolor="{bg}" style="background-color:{bg};border:2px solid {borda};border-radius:40px;">
                      <a href="{url}" target="_blank" rel="noopener" style="display:block;padding:15px 10px;font-family:{FF};font-weight:900;font-size:{fs};letter-spacing:{ls};text-transform:uppercase;white-space:nowrap;color:{cor};text-decoration:none;border-radius:40px;">{txt}</a>
                    </td></tr></table>
                </td>'''

def par_botoes(a, ua, b, ub):
    return f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
                {botao(a, ua, True)}
                <td class="btn-gap" width="16" style="width:16px;font-size:0;line-height:0;">&nbsp;</td>
                {botao(b, ub, False, 'btn-column-last')}
            </tr></table>'''

def bloco(conteudo, pad_ext, painel=False):
    """v03: sem moldura quadrada. painel=True: cartão claro arredondado."""
    bg = NOITE2 if painel else '#FFFFFF'
    return f'''<tr>
          <td class="mobile-padding" bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:{pad_ext};">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{bg}" style="background-color:{bg};border-radius:32px;"><tr>
                <td class="frame-pad" align="center" style="padding:{'40px 30px 40px 30px' if painel else '0 26px'};text-align:center;">
                  {conteudo}
                </td></tr></table>
          </td>
        </tr>'''

def card(img, alt, texto, url, cls='card-col'):
    return f'''<td class="{cls}" width="272" valign="top" style="width:272px;padding:0;">
                 <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{NOITE2}" style="background-color:{NOITE2};border-radius:26px;"><tr>
                 <td style="padding:12px 12px 22px 12px;">
                  <a href="{url}" target="_blank" rel="noopener" style="display:block;"><img class="card-img" src="{BASE}{img}" width="246" height="308" alt="{alt}" style="display:block;width:246px;height:308px;border:0;"></a>
                  <p style="margin:18px 6px 0 6px;height:72px;font-family:{FF};font-weight:700;font-size:17px;line-height:1.35;color:{AZUL};">{texto}</p>
                 </td></tr></table>
                </td>'''

def img_linha(arq, h, alt, bg='#FFFFFF'):
    return f'''<tr>
          <td bgcolor="{bg}" style="background-color:{bg};padding:0;line-height:0;font-size:0;">
            <img class="full-img" src="{BASE}{arq}" width="640" height="{h}" alt="{alt}" style="display:block;width:640px;height:{h}px;border:0;">
          </td>
        </tr>'''

P = f"margin:0 0 16px 0;font-family:{FF};font-size:17px;font-weight:500;line-height:1.55;color:{TXT};"
B = f"color:{AZUL};"

texto_principal = f'''<h1 style="margin:0 0 22px 0;font-family:{FF};font-weight:900;font-size:30px;line-height:1.15;color:{AZUL};">Ho, Ho, Ho:<br><span style="color:{CIANO};">fazer as malas,&nbsp;claro!</span></h1>
                  <p style="{P}">Depois de distribuir presentes e tornar mais especial o Natal de todo mundo, chegarão os dias que você fez por merecer: relaxar em <strong style="{B}">17 piscinas quentes</strong> e pegar aquele bronze perfeito para arrasar no Réveillon.</p>
                  <p style="{P}">Aliás, talvez você até resolva dar uma esticadinha no Vale e ver o ano novo chegando com <strong style="color:{AZUL};">show de fogos na piscina ondas</strong>.</p>
                  <div style="height:14px;line-height:14px;font-size:0;">&nbsp;</div>
                  {par_botoes('Reserve online 24 horas', HOTEL + 'reserve_online_24h', 'Reserve com o time do Vale', WHATS)}'''

texto_final = f'''<h2 style="margin:0 0 16px 0;font-family:{FF};font-weight:900;font-size:25px;line-height:1.2;color:{AZUL};">Você não precisa esperar pelas próximas férias para viver <span style="color:{CIANO};">dias especiais.</span></h2>
                  <p style="{P}">Ainda tem muita coisa boa para acontecer em <strong style="{B}">2026</strong>.</p>
                  <div style="height:10px;line-height:10px;font-size:0;">&nbsp;</div>
                  {par_botoes('Consulte as disponibilidades', HOTEL + 'consulte_disponibilidades', 'Reserve com o time do Vale', WHATS)}'''

html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>O que fazer entre o Natal e o Réveillon?</title>
<!-- EMKT Natal e Réveillon v02 (14/12/2026). Gerado por 00_RESOURCES/build_html.py; GIFs por _gif/make_gif.py e _gif/make_deco.py. -->
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@400;500;700;900&display=swap" rel="stylesheet">
<style type="text/css">
  body, table, td, a {{ -webkit-text-size-adjust:100%; -ms-text-size-adjust:100%; }}
  table, td {{ mso-table-lspace:0pt; mso-table-rspace:0pt; }}
  img {{ -ms-interpolation-mode:bicubic; border:0; outline:none; text-decoration:none; }}
  @media only screen and (max-width:660px) {{
    .email-wrapper {{ width:100% !important; }}
    .mobile-padding {{ padding-left:16px !important; padding-right:16px !important; }}
    .frame-pad {{ padding-left:18px !important; padding-right:18px !important; }}
    .hero-img, .full-img {{ width:100% !important; height:auto !important; }}
    .btn-column, .btn-column-last {{ display:block !important; width:100% !important; }}
    .btn-column {{ padding-bottom:12px !important; }}
    .btn-gap, .card-gap {{ display:none !important; }}
    .card-col {{ display:block !important; width:100% !important; padding-bottom:20px !important; }}
    .card-img {{ width:100% !important; height:auto !important; }}
  }}
</style>
<!--[if mso]><style type="text/css">body, table, td, a, p, h1, h2 {{ font-family:Arial, Helvetica, sans-serif !important; }}</style><![endif]-->
</head>
<body style="margin:0;padding:0;background-color:#E9EDF3;">

<!-- Pré-cabeçalho (proposta) -->
<div style="display:none;font-size:1px;color:#E9EDF3;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;">
  Ho, Ho, Ho: depois do Natal, 17 piscinas quentes esperando por você no Vale.
  &zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
</div>

<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#E9EDF3" style="background-color:#E9EDF3;">
  <tr><td align="center" style="padding:20px 0 24px 0;">

    <table role="presentation" class="email-wrapper" width="640" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="width:640px;max-width:640px;margin:0 auto;background-color:#ffffff;">

        <!-- TOPO BRANCO: guirlanda + logo + Experiências Únicas + a 1 hora de SP -->
        {img_linha('email_guirlanda_topo.jpg', 136, 'Guirlanda de Natal com bolas douradas e vermelhas')}
        <tr>
          <td align="center" style="padding:0 20px 26px 20px;">
            <a href="{SITE}logo_topo" target="_blank" rel="noopener" style="display:inline-block;"><img src="{BASE}logo-vale-suico.png" width="180" alt="Vale Suíço Resort" style="display:block;width:180px;height:auto;margin:0 auto;border:0;"></a>
            <p style="margin:14px 0 0 0;font-family:{FF};font-weight:900;font-size:14px;letter-spacing:3px;color:{AZUL};">EXPERIÊNCIAS ÚNICAS!</p>
            <p style="margin:6px 0 0 0;font-family:{FF};font-weight:700;font-size:11px;letter-spacing:2.6px;color:#545D73;">A 1 HORA DE SÃO PAULO</p>
          </td>
        </tr>

        <!-- LUZINHAS (GIF) + HERO (GIF 16x9): Papai Noel de costas na piscina de ondas -->
        {img_linha('email_luzes.gif', 60, '', NOITE)}
        <tr>
          <td bgcolor="{NOITE}" style="background-color:{NOITE};padding:0;line-height:0;font-size:0;">
            <a href="{HOTEL}hero" target="_blank" rel="noopener" style="display:block;"><img class="hero-img" src="{BASE}email_hero.gif" width="640" height="360" alt="O que fazer entre o Natal e o Réveillon? Papai Noel curtindo a piscina de ondas do Vale Suíço" style="display:block;width:640px;height:360px;border:0;"></a>
          </td>
        </tr>

        <!-- TEXTO PRINCIPAL -->
        {bloco(texto_principal, '46px 32px 6px 32px')}

        <!-- FOGOS (GIF) -->
        {img_linha('email_fogos.gif', 130, 'Fogos de Réveillon', NOITE)}

        <!-- CARDS 4x5 -->
        <tr>
          <td class="mobile-padding" bgcolor="{NOITE}" style="background-color:{NOITE};padding:0 40px 40px 40px;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
                {card('email_rio_lento.jpg', 'Vista aérea do Rio Lento e da borda infinita do Vale Suíço', 'As boias do Rio Lento estão esperando vocês!', HOTEL + 'card_rio_lento')}
                <td class="card-gap" width="16" style="width:16px;font-size:0;line-height:0;">&nbsp;</td>
                {card('email_loft_dog.jpg', 'Casal com cachorro em frente ao loft com vista aberta', 'O Vale tem Loft dog friendly, para trazer* seu cão de pequeno porte.', HOTEL + 'card_loft_dog', 'card-col card-col-last')}
            </tr></table>
          </td>
        </tr>

        <!-- BLOCO FINAL (cartão claro arredondado) -->
        {bloco(texto_final, '0 32px 34px 32px', True)}

        <!-- CONDIÇÕES -->
        <tr>
          <td class="mobile-padding" bgcolor="{NOITE}" style="background-color:{NOITE};padding:0 40px 30px 40px;">
            <p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:11px;line-height:1.6;color:#7A8299;text-align:center;">Consulte períodos disponíveis, condições e permanência mínima.<br>*Dogs de pequeno porte: consulte custo adicional e condições.</p>
          </td>
        </tr>

        <!-- 2ª GUIRLANDA (abre o rodapé branco) -->
        {img_linha('email_guirlanda_base.jpg', 111, 'Guirlanda de Natal')}

        <!-- RODAPÉ INSTITUCIONAL -->
        <tr>
          <td class="mobile-padding" style="background-color:#FFFFFF;padding:10px 32px 30px 32px;">
            <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%">
              <tr><td align="center" style="padding-bottom:12px;">
                <a href="{SITE}logo_rodape" target="_blank" style="text-decoration:none;display:inline-block;"><img src="{BASE}logo-vale-suico.png" alt="Vale Suíço Resort" width="115" style="width:115px;max-width:115px;height:auto;display:block;margin:0 auto;border:0;"></a>
              </td></tr>
              <tr><td align="center" style="padding-bottom:16px;">
                <p style="margin:0;font-family:{FF};font-size:12px;line-height:1.5;font-weight:700;color:#545D73;">Vale Suíço Resort, a 1 hora de São Paulo</p>
                <p style="margin:3px 0 0 0;font-family:{FF};font-size:11px;line-height:1.5;color:#6B7389;">Rodovia Fernão Dias, KM 931 &middot; Itapeva - MG</p>
              </td></tr>
              <tr><td align="center" style="padding-bottom:18px;">
                <p style="margin:0;font-family:{FF};font-size:11px;line-height:1.55;color:#6B7389;text-align:center;">As reservas online pelo site estão disponíveis 24h. O atendimento com o time do Vale ocorre em horário comercial.</p>
              </td></tr>
              <tr><td align="center">
                <table role="presentation" border="0" cellpadding="0" cellspacing="0" align="center"><tr>
                  <td style="padding:0 8px;"><a href="{SITE}rodape_site" target="_blank" style="font-family:{FF};font-size:11px;font-weight:700;color:#090909;text-decoration:underline;">Site Oficial</a></td><td style="color:#CBD5E1;">&bull;</td><td style="padding:0 8px;"><a href="https://www.instagram.com/valesuico/" target="_blank" style="font-family:{FF};font-size:11px;font-weight:700;color:#090909;text-decoration:underline;">Instagram @valesuico</a></td><td style="color:#CBD5E1;">&bull;</td><td style="padding:0 8px;"><a href="https://www.google.com/maps/place/Vale+Su%C3%AD%C3%A7o+Resort/@-22.787407,-46.230469,10z/data=!4m9!3m8!1s0x94ceaab61620879f:0x2fb2966b04ac4655!5m2!4m1!1i2!8m2!3d-22.7874073!4d-46.2304687!16s%2Fg%2F12qh15gf2?hl=pt-BR" target="_blank" style="font-family:{FF};font-size:11px;font-weight:700;color:#090909;text-decoration:underline;">Como Chegar</a></td>
                </tr></table>
              </td></tr>
            </table>
          </td>
        </tr>
    </table>

  </td></tr>
</table>
</body>
</html>
'''
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(html)
print('ok', BASE)
