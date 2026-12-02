from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.mandado import Mandado, Pessoa, Endereco

router = APIRouter(prefix="/api/mandados", tags=["mandados"])


@router.get("/")
def list_mandados(db: Session = Depends(get_db)):
    mandados = db.query(Mandado).all()
    result = []
    for m in mandados:
        endereco = db.query(Endereco).filter(Endereco.pessoa_id == m.pessoa_id).first()
        result.append({
            "id": m.id,
            "numero": m.numero,
            "status": m.status,
            "prioridade": m.prioridade,
            "pessoa": m.pessoa.nome if m.pessoa else None,
            "endereco": f"{endereco.logradouro}, {endereco.bairro or ''} - {endereco.cidade}" if endereco else None,
            "lat": endereco.latitude if endereco else None,
            "lng": endereco.longitude if endereco else None,
        })
    return result
