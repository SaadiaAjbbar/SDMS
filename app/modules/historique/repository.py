from sqlalchemy.orm import Session

from app.modules.historique.model import HistoriqueLivraison


class HistoriqueRepository:

    def __init__(self, session: Session):
        self.session = session

    # CREATE
    def add(self, historique: HistoriqueLivraison):
        self.session.add(historique)
        self.session.flush()
        return historique

    # READ ALL
    def get_all(self):
        return self.session.query(HistoriqueLivraison).order_by(
            HistoriqueLivraison.date_changement.desc()
        ).all()

    # READ BY COLIS
    def get_by_colis_id(self, colis_id: int):
        return self.session.query(HistoriqueLivraison).filter(
            HistoriqueLivraison.id_colis == colis_id
        ).order_by(
            HistoriqueLivraison.date_changement.asc()
        ).all()