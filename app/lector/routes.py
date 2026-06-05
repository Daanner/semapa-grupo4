from flask import Blueprint, render_template, request, jsonify
import datetime, random, string

lector_bp = Blueprint("lector", __name__)

MOCK_MEDIDORES = {
    "M-089234": {"contrato": "C-001234", "nombre": "Juan Carlos Mendoza", "direccion": "Av. Ayacucho 342", "ultima_lectura": 1284.5, "fecha_ultima": "2026-05-01"},
    "M-034567": {"contrato": "C-005678", "nombre": "María Flores Quispe",  "direccion": "Calle Sucre 112",  "ultima_lectura": 982.1,  "fecha_ultima": "2026-05-01"},
    "M-112233": {"contrato": "C-009999", "nombre": "Empresa COBOCE S.A.",  "direccion": "Zona Industrial",  "ultima_lectura": 45820.0,"fecha_ultima": "2026-05-01"},
}

lecturas_registradas = []

@lector_bp.route("/")
def index():
    return render_template("lector/index.html")

@lector_bp.route("/api/buscar-medidor", methods=["POST"])
def api_buscar_medidor():
    data = request.get_json()
    medidor_id = data.get("medidor_id", "")
    info = MOCK_MEDIDORES.get(medidor_id)
    if not info:
        return jsonify({"ok": False, "error": "Medidor no encontrado"}), 404
    return jsonify({"ok": True, "medidor": medidor_id, "info": info})

@lector_bp.route("/api/registrar-lectura", methods=["POST"])
def api_registrar_lectura():
    data = request.get_json()
    medidor_id = data.get("medidor_id")
    lectura = data.get("lectura")
    observacion = data.get("observacion", "")
    usuario = data.get("usuario", "campo_01")

    if not medidor_id or lectura is None:
        return jsonify({"ok": False, "error": "Datos incompletos"}), 400

    ref = "LEC-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=8))
    registro = {
        "referencia": ref,
        "medidor_id": medidor_id,
        "lectura_m3": float(lectura),
        "observacion": observacion,
        "usuario": usuario,
        "timestamp": datetime.datetime.now().isoformat(),
        "estado": "pendiente_sync",
    }
    lecturas_registradas.append(registro)
    return jsonify({"ok": True, "referencia": ref, "registro": registro})

@lector_bp.route("/api/lecturas-pendientes")
def api_lecturas_pendientes():
    return jsonify({"ok": True, "total": len(lecturas_registradas), "lecturas": lecturas_registradas[-10:]})
