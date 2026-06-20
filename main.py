import os
from fastapi import FastAPI, File, UploadFile
from supabase import create_client

app = FastAPI()

supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")
supabase = create_client(supabase_url, supabase_key)

@app.post("/scan")
async def scan_plate(placa: str):
    texto_detectado = placa.upper().strip().replace(" ", "").replace("-", "")
    
    try:
        query = supabase.table("vehiculos").select("autorizado").eq("placa", texto_detectado).execute()
        if query.data:
            is_auth = query.data["autorizado"]
            return {"placa": texto_detectado, "autorizado": is_auth}
    except Exception:
        pass
    
    return {"placa": texto_detectado, "autorizado": False}
