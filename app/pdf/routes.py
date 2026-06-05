from flask import Blueprint, render_template, request, jsonify, send_file
import io, datetime, random

pdf_bp = Blueprint("pdf", __name__)

MOCK_CONTRATOS = {
    "C-001234": {"nombre": "Juan Carlos Mendoza", "ci": "5234891",  "medidor": "M-089234", "direccion": "Av. Ayacucho 342, Sacaba",    "consumo_m3": 24.5,  "tarifa": "Doméstica",  "importe": 98.20,   "categoria": 1},
    "C-005678": {"nombre": "María Flores Quispe",  "ci": "7891234",  "medidor": "M-034567", "direccion": "Calle Sucre 112, Cercado",    "consumo_m3": 18.2,  "tarifa": "Doméstica",  "importe": 72.80,   "categoria": 1},
    "C-009999": {"nombre": "Empresa COBOCE S.A.",  "ci": "NIT-1234", "medidor": "M-112233", "direccion": "Zona Industrial Norte",        "consumo_m3": 320.0, "tarifa": "Industrial", "importe": 1840.00, "categoria": 6},
}

HISTORIAL_MOCK = [
    {"periodo": "2026-02", "consumo": 21.3, "importe": 85.20},
    {"periodo": "2026-03", "consumo": 23.1, "importe": 92.40},
    {"periodo": "2026-04", "consumo": 22.8, "importe": 91.20},
    {"periodo": "2026-05", "consumo": 24.5, "importe": 98.20},
]

@pdf_bp.route("/")
def index():
    return render_template("pdf/index.html")

@pdf_bp.route("/api/preview", methods=["POST"])
def api_preview():
    data = request.get_json()
    contrato_id = data.get("contrato", "C-001234")
    formato = data.get("formato", "media_carta")  # media_carta | rollo
    periodo = data.get("periodo", "2026-05")

    c = MOCK_CONTRATOS.get(contrato_id)
    if not c:
        return jsonify({"ok": False, "error": "Contrato no encontrado"}), 404

    return jsonify({
        "ok": True,
        "contrato": contrato_id,
        "formato": formato,
        "periodo": periodo,
        "datos": c,
        "historial": HISTORIAL_MOCK,
        "qr_url": f"/pdf/api/qr/{contrato_id}/{periodo}",
        "vencimiento": "2026-06-30",
        "codigo_pago": f"SEMP{contrato_id.replace('-','')}{periodo.replace('-','')}",
    })

@pdf_bp.route("/api/qr/<contrato>/<periodo>")
def api_qr(contrato, periodo):
    """Devuelve datos para el QR (en producción generaría PNG con qrcode lib)."""
    return jsonify({
        "contrato": contrato,
        "periodo": periodo,
        "url_validacion": f"https://semapa.gob.bo/validar/{contrato}/{periodo}",
    })
