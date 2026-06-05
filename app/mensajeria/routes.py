from flask import Blueprint, render_template, request, jsonify
import random, datetime

mensajeria_bp = Blueprint("mensajeria", __name__)

# ── Mock de contratos para el demo ────────────────────────
MOCK_CONTRATOS = {
    "C-001234": {"nombre": "Juan Carlos Mendoza", "ci": "5234891", "medidor": "M-089234", "direccion": "Av. Ayacucho 342, Sacaba", "consumo_m3": 24.5, "tarifa": "Domestica", "importe": 98.20},
    "C-005678": {"nombre": "María Flores Quispe",  "ci": "7891234", "medidor": "M-034567", "direccion": "Calle Sucre 112, Cercado",  "consumo_m3": 18.2, "tarifa": "Domestica", "importe": 72.80},
    "C-009999": {"nombre": "Empresa COBOCE S.A.",  "ci": "NIT-1234", "medidor": "M-112233", "direccion": "Zona Industrial Norte",    "consumo_m3": 320.0,"tarifa": "Industrial","importe": 1840.00},
}

def _mock_preaviso(contrato_id, periodo):
    c = MOCK_CONTRATOS.get(contrato_id)
    if not c:
        return None
    return {
        "contrato": contrato_id,
        "periodo": periodo,
        "nombre": c["nombre"],
        "ci": c["ci"],
        "medidor": c["medidor"],
        "direccion": c["direccion"],
        "consumo_m3": c["consumo_m3"],
        "tarifa": c["tarifa"],
        "importe": c["importe"],
        "mensaje": (
            f"Estimado/a {c['nombre'].split()[0]}, SEMAPA le recuerda que su preaviso de consumo "
            f"de agua correspondiente al período {periodo} es de Bs {c['importe']:.2f}, "
            f"con un consumo registrado de {c['consumo_m3']} m³."
        ),
        "enviado_en": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

# ── Vistas ────────────────────────────────────────────────
@mensajeria_bp.route("/")
def index():
    return render_template("mensajeria/index.html")

# ── API ───────────────────────────────────────────────────
@mensajeria_bp.route("/api/enviar", methods=["POST"])
def api_enviar():
    data = request.get_json()
    contrato_id = data.get("contrato") or data.get("ci") or data.get("medidor", "C-001234")
    periodo = data.get("periodo", "2026-05")
    canal = data.get("canal", "email")

    # Mapear CI o medidor a contrato si es necesario
    if not contrato_id.startswith("C-"):
        for cid, info in MOCK_CONTRATOS.items():
            if info["ci"] == contrato_id or info["medidor"] == contrato_id:
                contrato_id = cid
                break

    preaviso = _mock_preaviso(contrato_id, periodo)
    if not preaviso:
        return jsonify({"ok": False, "error": "Contrato no encontrado"}), 404

    return jsonify({
        "ok": True,
        "canal": canal,
        "preaviso": preaviso,
        "cola": "semapa.preavisos",
        "estado": "encolado",
    })

@mensajeria_bp.route("/api/estado-cola")
def api_estado_cola():
    return jsonify({
        "cola": "semapa.preavisos",
        "mensajes_pendientes": random.randint(0, 12),
        "enviados_hoy": random.randint(800, 1200),
        "errores": random.randint(0, 5),
        "broker": "RabbitMQ",
        "estado": "activo",
    })
