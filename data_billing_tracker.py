import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

class DataBillingTracker:
    def __init__(self, price_per_mb: float):
        self.price_per_mb = price_per_mb
        self.total_consumption_bytes = 0

    def process_packet(self, packet_size_bytes: int, is_successful_delivery: bool) -> None:
        if is_successful_delivery:
            self.total_consumption_bytes += packet_size_bytes
        else:
            logging.warning("Packet loss detected. User not billed for this packet.")

    def calculate_final_balance(self) -> float:
        actual_mb = self.total_consumption_bytes / (1024 * 1024)
        total_cost = actual_mb * self.price_per_mb
        return round(total_cost, 4)

    def reset_billing(self) -> None:
        self.total_consumption_bytes = 0
        logging.info("Billing cycle reset.")

if __name__ == "__main__":
    tracker = DataBillingTracker(price_per_mb=0.015)

    tracker.process_packet(1048576, True)   
    tracker.process_packet(500000, False)   
    tracker.process_packet(2097152, True)   

    print(f"Final Bill: ${tracker.calculate_final_balance()}")
