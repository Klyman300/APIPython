import logging
from config.config import SLATE_API_KEY, J1_API_KEY, SLATE_API_URL, J1_API_URL
from slate_crm.client import SlateCRMClient
from j1_test.client import J1TestClient

logging.basicConfig(level=logging.INFO)


def main():
    logging.info("Starting middleware...")
    slate_client = SlateCRMClient(SLATE_API_KEY, SLATE_API_URL)
    j1_client = J1TestClient(J1_API_KEY, J1_API_URL)
    # Example: Fetch data from Slate and send to J1
    slate_data = slate_client.get_data()
    response = j1_client.send_data(slate_data)
    logging.info(f"J1 response: {response}")


if __name__ == "__main__":
    main()
