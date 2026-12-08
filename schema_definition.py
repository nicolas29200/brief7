import os
import pandas as pd
from datetime import date
from sqlalchemy import create_engine, ForeignKey, select, func, update, delete
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session

print("SQLAlchemy 2.0 importé avec succès !")

engine = create_engine('postgresql+psycopg://postgres:postgres@localhost:5432/claimguard_db', echo=False)

class Base(DeclarativeBase):
    pass

print("Moteur et Base Déclarative initialisés !")


class DimClient(Base):
    __tablename__ = "dim_client"

    client_key: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    age: Mapped[int] = mapped_column()
    sexe: Mapped[str] = mapped_column()
    nb_enfants: Mapped[int] = mapped_column()

    # Relation vers la table de faits
    contrats: Mapped[list["FactFraisMedicaux"]] = relationship(back_populates="client")

class DimSante(Base):
    __tablename__ = "dim_sante"

    sante_key: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    bmi: Mapped[float] = mapped_column()
    fumeur: Mapped[bool] = mapped_column()

    # Relation vers la table de faits
    contrats: Mapped[list["FactFraisMedicaux"]] = relationship(back_populates="sante")

class DimRegion(Base):
    __tablename__ = "dim_region"

    region_key: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    nom_region: Mapped[str] = mapped_column()

    # Relation vers la table de faits
    contrats: Mapped[list["FactFraisMedicaux"]] = relationship(back_populates="region")


class FactFraisMedicaux(Base):
    __tablename__ = "fact_frais_medicaux"

    id_contrat: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    client_key: Mapped[int] = mapped_column(ForeignKey("dim_client.client_key"), nullable=False)
    sante_key: Mapped[int] = mapped_column(ForeignKey("dim_sante.sante_key"), nullable=False)
    region_key: Mapped[int] = mapped_column(ForeignKey("dim_region.region_key"), nullable=False)
    charges: Mapped[float] = mapped_column(nullable=False)

    # Relations vers les dimensions
    client: Mapped["DimClient"] = relationship(back_populates="contrats")
    sante: Mapped["DimSante"] = relationship(back_populates="contrats")
    region: Mapped["DimRegion"] = relationship(back_populates="contrats")

def init_db(engine):
    # Recrée les tables pour garantir les clés primaires / étrangères définies ici
    Base.metadata.create_all(engine)

init_db(engine)