"""Rank merchant IDs by repeated low-value payments and compare how changing the screening threshold affects review volume."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
import csv
import sqlite3
from decimal import Decimal


def screen(records, cap):
    db=sqlite3.connect(':memory:')
    try:
        db.execute("CREATE TABLE tx(merchant INTEGER, day TEXT, token TEXT, cents INTEGER)")
        db.executemany("INSERT INTO tx VALUES (?,?,?,?)", records)
        return db.execute((ROOT/'screen.sql').read_text(),{'cap':cap}).fetchall()
    finally:
        db.close()


def analyze():
    with (ROOT/'Data/transaction.csv').open() as f:
        records=[(int(r['id_merchant']),r['date'][:7],r['card'],int(Decimal(r['amount'])*100))
                 for r in csv.DictReader(f)]
    rows=[]
    for cap in [200,500,1000]:
        for merchant,count,groups,small,n in screen(records,cap):
            rows.append([f"ID {merchant} · < $%d"%(cap//100),count,groups,small,n,100*count/n])
    return rows


if __name__ == "__main__":
    from report import publish
    publish(analyze())
