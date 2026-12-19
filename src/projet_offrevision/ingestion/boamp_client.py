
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
 
 
def save_notices(data: dict) -> Path:
    """
    Sauvegarde les avis BOAMP au format JSON dans data/raw/boamp/.
    """

    project_root = Path(__file__).resolve().parents[3]

    output_dir = project_root / "data" / "raw" / "boamp"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "notices.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    return output_file


def save_notices(data: dict) -> Path:
    """
    Sauvegarde les avis BOAMP au format JSON dans data/raw/boamp/.
    """

    project_root = Path(__file__).resolve().parents[3]

    output_dir = project_root / "data" / "raw" / "boamp"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "notices.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    return output_file
