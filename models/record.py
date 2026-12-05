from database import create_record, get_record_by_id, init_db


class Record:
    def __init__(self, id, device_id, timestamp, humidity, temperature, pressure):
        self.__id = id
        self.__device_id = device_id
        self.timestamp = timestamp
        self.humidity = humidity
        self.temperature = temperature
        self.pressure = pressure

    def get_id(self):
        return self.__id

    def get_device_id(self):
        return self.__device_id

    def create_record(self):
        init_db()
        create_record(
            self.__id,
            self.__device_id,
            self.humidity,
            self.temperature,
            self.pressure,
            self.timestamp,
        )

    def get_record(self):
        return get_record_by_id(self.__id)
