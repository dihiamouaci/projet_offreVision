
from projet_offrevision.ingestion.boamp_client import get_latest_notices


def main():
    data = get_latest_notices(limit=5)

    print(f"Nombre total d'avis : {data['total_count']}")
    print(f"Nombre d'avis récupérés : {len(data['results'])}")

    for notice in data["results"]:
        print("-" * 60)
        print(f"Identifiant : {notice['idweb']}")
        print(f"Objet : {notice['objet']}")
        print(f"Acheteur : {notice['nomacheteur']}")
        print(f"Date de publication : {notice['dateparution']}")


if __name__ == "__main__":
    main()
