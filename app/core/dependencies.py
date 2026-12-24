from typing import Generator

from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.modules.zones.repository import ZoneRepository
from app.modules.zones.service import ServiceZone

from app.modules.clients.repository import ClientRepository
from app.modules.clients.service import ServiceClient

from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.service import ServiceDestinataire

from app.modules.livreurs.repository import LivreurRepository
from app.modules.livreurs.service import ServiceLivreur
from app.modules.colis.repository import ColisRepository
from app.modules.colis.service import ServiceColis

from app.modules.historique.repository import HistoriqueRepository
from app.modules.historique.service import ServiceHistorique

def get_session() -> Generator[Session, None, None]:
    with SessionLocal() as session:
        yield session


def get_zone_repository(session: Session = Depends(get_session)):
    return ZoneRepository(session)


def get_zone_service(repository=Depends(get_zone_repository)):
    return ServiceZone(repository)


def get_client_repository(session: Session = Depends(get_session)):
    return ClientRepository(session)


def get_client_service(repository=Depends(get_client_repository)):
    return ServiceClient(repository)


def get_destinataire_repository(session: Session = Depends(get_session)):
    return DestinataireRepository(session)


def get_destinataire_service(repository=Depends(get_destinataire_repository)):
    return ServiceDestinataire(repository)


def get_livreur_repository(session: Session = Depends(get_session)):
    return LivreurRepository(session)


def get_livreur_service(repository=Depends(get_livreur_repository)):
    return ServiceLivreur(repository)

def get_historique_repository(
    session: Session = Depends(get_session)
):
    return HistoriqueRepository(session)


def get_historique_service(
    repository: HistoriqueRepository = Depends(get_historique_repository)
):
    return ServiceHistorique(repository)


def get_colis_repository(
    session: Session = Depends(get_session)
):
    return ColisRepository(session)


def get_colis_service(
    colis_repository: ColisRepository = Depends(get_colis_repository),
    historique_repository: HistoriqueRepository = Depends(get_historique_repository),
    livreur_repository: LivreurRepository = Depends(get_livreur_repository)
):
    return ServiceColis(
        colis_repository,
        historique_repository,
        livreur_repository
    )