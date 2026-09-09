"""
Simple QR Code Generator

Usage:
    python qr_generator.py "https://example.com"
    python qr_generator.py "Hello world" -o hello_qr.png
    python qr_generator.py "https://example.com" -o my_qr.png --size 15
"""

import argparse
import qrcode


def generate_qr(
    text: str,
    output_path: str = "qr_code.png",
    box_size: int = 10,
    border: int = 4,
):
    """Generate a QR code image from text/URL.

    Args:
        text: The text or URL to encode.
        output_path: Where to save the image (.png).
        box_size: Pixel size of each QR box.
        border: Thickness of the white border (in boxes).
    """
    qr = qrcode.QRCode(
        version=None,  # Auto-size based on content
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )

    qr.add_data(text)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output_path)

    print(f"QR code saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate a QR code from text or a URL."
    )

    parser.add_argument(
        "text",
        help="Text or URL to encode",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="qr_code.png",
        help="Output file path (default: qr_code.png)",
    )
    parser.add_argument(
        "--size",
        type=int,
        default=10,
        help="Box size in pixels (default: 10)",
    )
    parser.add_argument(
        "--border",
        type=int,
        default=4,
        help="Border thickness in boxes (default: 4)",
    )

    args = parser.parse_args()

    generate_qr(
        args.text,
        args.output,
        args.size,
        args.border,
    )


if __name__ == "__main__":
    main()