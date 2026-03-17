from flask import Flask, jsonify
from flask_cors import CORS
import oracledb

app = Flask(__name__)
CORS(app)

conn = oracledb.connect(
    user="RM564615",
    password="101103",
    dsn="oracle.fiap.com.br:1521/ORCL"
)

@app.route("/")
def herois():

    cursor = conn.cursor()

    cursor.execute("SELECT nome, classe, hp_atual, status FROM TB_HEROIS")

    lista = []

    for row in cursor:
        lista.append({
            "nome": row[0],
            "classe": row[1],
            "hp": row[2],
            "status": row[3]
        })

    return jsonify(lista)


@app.route("/turno")
def turno():

    cursor = conn.cursor()

    cursor.execute("""
    DECLARE
        v_dano_nevoa NUMBER := 10;

        CURSOR c_herois IS
            SELECT id_heroi, hp_atual
            FROM TB_HEROIS
            WHERE status = 'ATIVO';

    BEGIN
        FOR r IN c_herois LOOP

            UPDATE TB_HEROIS
            SET hp_atual = hp_atual - v_dano_nevoa
            WHERE id_heroi = r.id_heroi;

            UPDATE TB_HEROIS
            SET status = 'CAIDO'
            WHERE id_heroi = r.id_heroi
            AND hp_atual <= 0;

        END LOOP;

        COMMIT;
    END;
    """)

    return {"mensagem": "Turno executado!"}


app.run(debug=True)