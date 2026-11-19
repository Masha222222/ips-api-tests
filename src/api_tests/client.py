import allure
import requests


class PumpsClient:
    def __init__(self, base_url):
        self.base_url = base_url

    @allure.step("GET: получить статус помпы {pump_id}")
    def get_status(self, pump_id):
        url = f"{self.base_url}/api/v1/pumps/{pump_id}/status"
        return requests.get(url, timeout=10)

    @allure.step("GET: получить предупреждения помпы {pump_id}")
    def get_alerts(self, pump_id):
        url = f"{self.base_url}/api/v1/pumps/{pump_id}/alerts"
        return requests.get(url, timeout=10)

    @allure.step("DELETE: удалить предупреждение помпы {pump_id}")
    def delete_alert(self, pump_id, alert):
        url = f"{self.base_url}/api/v1/pumps/{pump_id}/alerts"
        return requests.delete(url, json=alert, timeout=10)

    @allure.step("DELETE: удалить все предупреждения помпы {pump_id}")
    def delete_all_alerts(self, pump_id):
        url = f"{self.base_url}/api/v1/pumps/{pump_id}/alerts/all"
        return requests.delete(url, timeout=10)

    @allure.step("POST: отправить телеметрию помпы {pump_id}")
    def send_telemetry(self, pump_id, payload):
        url = f"{self.base_url}/api/v1/pumps/{pump_id}/telemetry"
        return requests.post(url, json=payload, timeout=10)

    @allure.step("POST: сбросить блокировку помпы {pump_id}")
    def reset_block(self, pump_id):
        url = f"{self.base_url}/api/v1/pumps/{pump_id}/block/reset"
        return requests.post(url, timeout=10)

    @allure.step("POST: запрос к alerts/all помпы {pump_id}")
    def post_all_alerts(self, pump_id):
        url = f"{self.base_url}/api/v1/pumps/{pump_id}/alerts/all"
        return requests.post(url, timeout=10)