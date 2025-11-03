import streamlit as st
import boto3
import pandas as pd
from boto3.dynamodb.conditions import Key
from datetime import datetime, timedelta

st.set_page_config(page_title="CityFlow - Trafic IDF", layout="wide")

dynamodb = boto3.resource('dynamodb', region_name='eu-west-3')
table = dynamodb.Table('CityFlowTrafficData')

st.title("🚇 CityFlow - Trafic en Temps Réel (Démo)")
st.markdown("_Prototype démonstratif - Données simulées_")

# Plage horaire à afficher
minutes = st.slider("Minutes précédentes", 10, 180, 60)
since = (datetime.utcnow() - timedelta(minutes=minutes)).isoformat()

lines = ["METRO_1", "METRO_4", "METRO_13", "RER_A", "RER_B", "TRAM_T3A", "TRAM_T2"]
data = []

for line in lines:
    response = table.query(
        KeyConditionExpression=Key('line_id').eq(line) & Key('timestamp').gt(since)
    )
    for item in response['Items']:
        data.append(item)

if data:
    df = pd.DataFrame(data)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    st.dataframe(df.sort_values('timestamp', ascending=False))

    st.subheader("📈 Niveau de Perturbation par Ligne")
    chart_data = df.groupby('line_id')['delay_level'].mean().reset_index()
    st.bar_chart(chart_data.set_index('line_id'))
else:
    st.warning("Aucune donnée disponible dans cette plage horaire.")
