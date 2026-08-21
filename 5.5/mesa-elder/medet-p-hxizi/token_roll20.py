#!/usr/bin/env python3
"""
token_roll20.py — converte uma imagem qualquer em um token circular pronto
para o Roll20 (PNG com fundo transparente, borda e anel opcional de status).

Uso basico:
    python3 token_roll20.py retrato.png

Uso completo:
    python3 token_roll20.py retrato.png \
        --saida medet_token.png \
        --tamanho 512 \
        --zoom 1.15 \
        --deslocamento-y -0.08 \
        --cor-borda "#C9A227" \
        --espessura 14 \
        --anel-externo "#1B1B1B"

Requisitos:
    pip install pillow
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:
    sys.exit("Pillow nao encontrado. Instale com: pip install pillow")


SUPERSAMPLE = 4  # renderiza maior e reduz depois, para borda sem serrilhado


def hex_para_rgba(valor: str, alpha: int = 255):
    v = valor.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    if len(v) != 6:
        raise argparse.ArgumentTypeError(f"cor invalida: {valor}")
    r, g, b = (int(v[i:i + 2], 16) for i in (0, 2, 4))
    return (r, g, b, alpha)


def recortar_quadrado(img: Image.Image, zoom: float, dx: float, dy: float) -> Image.Image:
    """Recorta um quadrado da imagem aplicando zoom e deslocamento relativo."""
    l, a = img.size
    lado = int(min(l, a) / max(zoom, 0.01))
    lado = max(1, min(lado, min(l, a)))

    cx = l / 2 + dx * l
    cy = a / 2 + dy * a

    esq = int(round(cx - lado / 2))
    topo = int(round(cy - lado / 2))
    esq = max(0, min(esq, l - lado))
    topo = max(0, min(topo, a - lado))

    return img.crop((esq, topo, esq + lado, topo + lado))


def montar_token(
    origem: Path,
    saida: Path,
    tamanho: int,
    zoom: float,
    dx: float,
    dy: float,
    cor_borda,
    espessura: int,
    anel_externo,
    sombra: bool,
):
    img = Image.open(origem).convert("RGBA")
    img = recortar_quadrado(img, zoom, dx, dy)

    grande = tamanho * SUPERSAMPLE
    img = img.resize((grande, grande), Image.LANCZOS)

    # mascara circular
    mascara = Image.new("L", (grande, grande), 0)
    ImageDraw.Draw(mascara).ellipse((0, 0, grande - 1, grande - 1), fill=255)

    tela = Image.new("RGBA", (grande, grande), (0, 0, 0, 0))

    if sombra:
        halo = Image.new("RGBA", (grande, grande), (0, 0, 0, 0))
        ImageDraw.Draw(halo).ellipse(
            (0, 0, grande - 1, grande - 1), fill=(0, 0, 0, 110)
        )
        halo = halo.filter(ImageFilter.GaussianBlur(grande * 0.02))
        tela = Image.alpha_composite(tela, halo)

    recorte = Image.new("RGBA", (grande, grande), (0, 0, 0, 0))
    recorte.paste(img, (0, 0), mascara)
    tela = Image.alpha_composite(tela, recorte)

    desenho = ImageDraw.Draw(tela)
    esp = max(1, espessura * SUPERSAMPLE)

    # borda principal, desenhada para dentro do circulo
    meio = esp / 2
    desenho.ellipse(
        (meio, meio, grande - 1 - meio, grande - 1 - meio),
        outline=cor_borda,
        width=esp,
    )

    # anel externo fino, opcional (ajuda a destacar no mapa)
    if anel_externo is not None:
        esp_ext = max(1, esp // 3)
        m2 = esp_ext / 2
        desenho.ellipse(
            (m2, m2, grande - 1 - m2, grande - 1 - m2),
            outline=anel_externo,
            width=esp_ext,
        )

    token = tela.resize((tamanho, tamanho), Image.LANCZOS)

    # garante transparencia limpa fora do circulo
    corte = Image.new("L", (grande, grande), 0)
    ImageDraw.Draw(corte).ellipse((0, 0, grande - 1, grande - 1), fill=255)
    corte = corte.resize((tamanho, tamanho), Image.LANCZOS)
    alpha = token.getchannel("A").point(lambda p: p)
    token.putalpha(Image.composite(alpha, Image.new("L", token.size, 0), corte))

    saida.parent.mkdir(parents=True, exist_ok=True)
    token.save(saida, "PNG", optimize=True)
    return token


def main():
    p = argparse.ArgumentParser(
        description="Gera um token circular para o Roll20 a partir de uma imagem."
    )
    p.add_argument("origem", type=Path, help="imagem de entrada (png/jpg/webp)")
    p.add_argument("--saida", type=Path, default=None, help="arquivo de saida .png")
    p.add_argument(
        "--tamanho", type=int, default=512,
        help="lado do token em pixels (Roll20 aceita a partir de 280; 512 e o ideal)"
    )
    p.add_argument(
        "--zoom", type=float, default=1.0,
        help="1.0 usa o maior quadrado possivel; 1.3 aproxima no rosto"
    )
    p.add_argument(
        "--deslocamento-x", dest="dx", type=float, default=0.0,
        help="deslocamento horizontal do recorte, de -0.5 a 0.5"
    )
    p.add_argument(
        "--deslocamento-y", dest="dy", type=float, default=0.0,
        help="deslocamento vertical do recorte; use negativo para subir ate o rosto"
    )
    p.add_argument("--cor-borda", type=hex_para_rgba, default=hex_para_rgba("#C9A227"))
    p.add_argument("--espessura", type=int, default=12, help="espessura da borda em px")
    p.add_argument(
        "--anel-externo", type=hex_para_rgba, default=None,
        help="cor de um anel externo fino (opcional), ex: '#1B1B1B'"
    )
    p.add_argument("--sem-sombra", action="store_true", help="desativa a sombra suave")

    args = p.parse_args()

    if not args.origem.exists():
        sys.exit(f"arquivo nao encontrado: {args.origem}")

    saida = args.saida or args.origem.with_name(args.origem.stem + "_token.png")

    montar_token(
        origem=args.origem,
        saida=saida,
        tamanho=args.tamanho,
        zoom=args.zoom,
        dx=args.dx,
        dy=args.dy,
        cor_borda=args.cor_borda,
        espessura=args.espessura,
        anel_externo=args.anel_externo,
        sombra=not args.sem_sombra,
    )
    print(f"token gerado: {saida} ({args.tamanho}x{args.tamanho} px, PNG com alpha)")


if __name__ == "__main__":
    main()
