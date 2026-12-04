import qrcode
from qrcode.constants import ERROR_CORRECT_L

# El módulo qrcode ya fue importado, el comentario es informativo
# checar la documentación en pypi
def generar_qr(datos, nombre_archivo):
    """Genera un código QR y lo guarda como un archivo PNG."""
    qr = qrcode.QRCode(
        version=1,
        # Nivel de corrección de error bajo (L), suele ser suficiente
        error_correction=ERROR_CORRECT_L,
        box_size=10,
        border = 4
    )
    qr.add_data(datos)
    # Calcula el tamaño mínimo del código necesario para los datos
    qr.make(fit=True)
    img=qr.make_image(fill_color="black", back_color="white")
    img.save(f"{nombre_archivo}.png")

# --- Ejecución del Programa ---
if __name__ == "__main__":
    datos_qr = "www.python.org"
    nombre_archivo = "codigo_qr"
    
    try:
        generar_qr(datos_qr, nombre_archivo)
        print(f"✅ Código QR generado exitosamente como '{nombre_archivo}.png'")
    except Exception as e:
        print(f"❌ Ocurrió un error al generar el código QR: {e}")
