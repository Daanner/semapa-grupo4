from flask import Blueprint, render_template, request, jsonify

totem_bp = Blueprint("totem", __name__)

MOCK_DEUDAS = {
    "5234891": {"nombre": "Juan Carlos Mendoza", "contrato": "C-001234", "medidor": "M-089234",
                "deuda_total": 196.40, "cuotas": [
                    {"periodo": "2026-04", "importe": 91.20, "estado": "vencida"},
                    {"periodo": "2026-05", "importe": 98.20, "estado": "pendiente"},
                    {"periodo": "2026-06", "importe":  7.00, "estado": "cargo_mora"},
                ]},
    "7891234": {"nombre": "María Flores Quispe", "contrato": "C-005678", "medidor": "M-034567",
                "deuda_total": 0, "cuotas": []},
    "NIT-1234": {"nombre": "Empresa COBOCE S.A.", "contrato": "C-009999", "medidor": "M-112233",
                 "deuda_total": 3680.00, "cuotas": [
                    {"periodo": "2026-03", "importe": 1840.00, "estado": "vencida"},
                    {"periodo": "2026-04", "importe": 1840.00, "estado": "vencida"},
                ]},
}

@totem_bp.route("/")
def index():
    return render_template("totem/index.html")

@totem_bp.route("/api/consultar", methods=["POST"])
def api_consultar():
    data = request.get_json()
    ci = data.get("ci") or data.get("medidor") or data.get("contrato", "")

    # Buscar por CI, medidor o contrato
    result = MOCK_DEUDAS.get(ci)
    if not result:
        for k, v in MOCK_DEUDAS.items():
            if v["medidor"] == ci or v["contrato"] == ci:
                result = v
                break

    if not result:
        return jsonify({"ok": False, "error": "No se encontró el registro"}), 404

    return jsonify({"ok": True, "datos": result})
