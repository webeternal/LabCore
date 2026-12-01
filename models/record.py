class Record:
    def __init__(self, id, device_id, timestamp, humidity, temperature, pressure):
        self.__id = id
        self.__device_id = device_id
        self.timestamp = timestamp
        self.humidity = humidity
        self.temperature = temperature
        self.pressure = pressure

    def create_record(self):
        pass  # TODO: INSERT DB FUNCTION

    def get_record(self):
        pass  # TODO: INSERT DB FUNCTION
