import json
import os

#Sadece JSON dosyalarından veri okuma ve yazma işlemlerinden sorumludur.
class FileManager:
    ROOMS_FILE = "rooms.json"
    RES_FILE = "reservations.json"

    @classmethod
    def load_rooms(cls):
        if not os.path.exists(cls.ROOMS_FILE) or os.path.getsize(cls.ROOMS_FILE) == 0:
            default_rooms = [
                {"room_no": 101, "type": "Tek Kişilik", "capacity": 1, "price": 1000},
                {"room_no": 102, "type": "Çift Kişilik", "capacity": 2, "price": 1500},
                {"room_no": 201, "type": "Aile Odası", "capacity": 4, "price": 2500},
                {"room_no": 301, "type": "Suit", "capacity": 3, "price": 4000}
            ]
            cls.save_rooms(default_rooms)
            return default_rooms

        try:
            with open(cls.ROOMS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            default_rooms = [
                {"room_no": 101, "type": "Tek Kişilik", "capacity": 1, "price": 1000},
                {"room_no": 102, "type": "Çift Kişilik", "capacity": 2, "price": 1500},
                {"room_no": 201, "type": "Aile Odası", "capacity": 4, "price": 2500},
                {"room_no": 301, "type": "Suit", "capacity": 3, "price": 4000}
            ]
            cls.save_rooms(default_rooms)
            return default_rooms

    @classmethod
    def save_rooms(cls, rooms):
        with open(cls.ROOMS_FILE, "w", encoding="utf-8") as f:
            json.dump(rooms, f, ensure_ascii=False, indent=4)

    @classmethod
    def load_reservations(cls):
        if not os.path.exists(cls.RES_FILE) or os.path.getsize(cls.RES_FILE) == 0:
            cls.save_reservations([])
            return []

        try:
            with open(cls.RES_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            cls.save_reservations([])
            return []

    @classmethod
    def save_reservations(cls, reservations):
        with open(cls.RES_FILE, "w", encoding="utf-8") as f:
            json.dump(reservations, f, ensure_ascii=False, indent=4)