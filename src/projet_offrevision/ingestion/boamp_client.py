
import requests
import json
from pathlib import Path

BOAMP_API_URL = (
    "https://boamp-datadila.opendatasoft.com/"
    "api/explore/v2.1/catalog/datasets/boamp/records"
)


def get_latest_notices(limit: int = 5) -> dict:
    """
    Récupère les derniers avis publiés sur le BOAMP.
    """

    params = {
        "limit": limit,
        "order_by": "dateparution desc",
        "select": (
            "idweb,objet,nomacheteur,dateparution,"
            "datelimitereponse,type_marche,url_avis"
        ),
    }

    response = requests.get(
        BOAMP_API_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    return response.json()
 