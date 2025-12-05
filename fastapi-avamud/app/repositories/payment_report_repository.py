# app/repositories/payment_report_repository.py

from sqlmodel import Session, select, func, col, case
from sqlalchemy import Integer
from datetime import datetime
from typing import List, Dict, Any
from app.models.models import Payment, User, PaymentStatus


class PaymentReportRepository:

    def get_inadimplentes(self, session: Session) -> List[Dict[str, Any]]:
        """
        Retorna lista de usuários com pagamentos vencidos e não pagos.
        """
        # Regra: Status não é APROVADO e data_vencimento < hoje
        hoje = datetime.now()

        statement = (
            select(
                User.id,
                User.nome,
                User.email,
                User.telefone,
                func.sum(Payment.valor).label("total_devido"),
                func.count(Payment.id).label("qtd_boletos"),
                # Calcula média de dias de atraso usando julianday (SQLite)
                func.avg(func.julianday(hoje) - func.julianday(Payment.data_vencimento)).label("dias_atraso")
            )
            .join(Payment)
            .where(Payment.status != PaymentStatus.APROVADO)
            .where(Payment.data_vencimento < hoje)
            .group_by(User.id, User.nome, User.email, User.telefone)
        )

        results = session.exec(statement).all()

        # Converte o resultado (Row) para dicionário para o Service processar
        return [
            {
                "user_id": r[0],
                "nome": r[1],
                "email": r[2],
                "telefone": r[3],
                "total_devido": float(r[4]),
                "quantidade_boletos_abertos": r[5],
                "dias_atraso_medio": int(r[6]) if r[6] else 0
            }
            for r in results
        ]

    def get_arrecadacao_por_periodo(self, session: Session, ano: int) -> List[Dict[str, Any]]:
        """
        Retorna o total arrecadado vs pendente agrupado por mês do ano informado.
        """
        # Extrai o mês da data de vencimento usando strftime (SQLite)
        mes_col = func.cast(func.strftime('%m', Payment.data_vencimento), Integer).label('mes')

        statement = (
            select(
                mes_col,
                # Soma valor SE status == APROVADO
                func.sum(case((Payment.status == PaymentStatus.APROVADO, Payment.valor), else_=0)).label(
                    "total_arrecadado"),
                # Soma valor SE status != APROVADO
                func.sum(case((Payment.status != PaymentStatus.APROVADO, Payment.valor), else_=0)).label(
                    "total_pendente"),
                func.count(Payment.id).label("qtd_total")
            )
            .where(func.cast(func.strftime('%Y', Payment.data_vencimento), Integer) == ano)
            .group_by(mes_col)
            .order_by(mes_col)
        )

        results = session.exec(statement).all()

        return [
            {
                "mes": f"{ano}-{int(r[0]):02d}",  # Formato YYYY-MM
                "total_arrecadado": float(r[1]) if r[1] else 0.0,
                "total_pendente": float(r[2]) if r[2] else 0.0,
                "qtd_pagamentos_confirmados": r[3]
            }
            for r in results
        ]