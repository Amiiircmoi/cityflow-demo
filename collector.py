import boto3
import random
from datetime import datetime
import time

dynamodb = boto3.resource('dynamodb', region_name='eu-west-3')
table = dynamodb.Table('CityFlowTrafficData')

# Lignes fictives (transports en commun)
LINES = ["METRO_1", "METRO_4", "METRO_13", "RER_A", "RER_B", "TRAM_T3A", "TRAM_T2"]

def simulate_traffic(line):
    # Données générées aléatoirement
    return {
        'line_id': line,
        'timestamp': datetime.utcnow().isoformat(),
        'status': random.choice(['Normal', 'Perturbé', 'Interrompu']),
        'delay_level': random.randint(0, 5),
        'passenger_density': random.randint(30, 100),
        'message': random.choice([
            "Trafic fluide",
            "Interruption momentanée",
            "Trafic ralenti entre deux stations",
            "Incident technique en cours",
            "Travaux de maintenance programmés"
        ])
    }

def main():
    for line in LINES:
        data = simulate_traffic(line)
        print(f"Inserting data: {data}")
        table.put_item(Item=data)

if __name__ == "__main__":
    main()
