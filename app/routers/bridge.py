from fastapi import APIRouter, Depends, Header, HTTPException
from app.config import settings

router = APIRouter(prefix="/bridge", tags=["bridge"])

# O token será verificado para garantir que apenas o Hermes consiga interagir
# Você deve definir essa variável BRIDGE_TOKEN no seu .env
def verify_token(x_bridge_token: str = Header(...)):
    # Fallback para um valor padrão caso não esteja no settings, 
    # mas o ideal é que esteja no seu .env
    token = getattr(settings, "bridge_token", "default_secret")
    if x_bridge_token != token:
        raise HTTPException(status_code=403, detail="Não autorizado")
    return True

@router.post("/execute")
async def execute_command(command: dict, authorized: bool = Depends(verify_token)):
    # Aqui vamos processar os comandos que o Hermes enviar
    # Exemplo simples de implementação
    return {"status": "recebido", "acao": command}
