class AudioController:
    def __init__(self) -> None:
        self.muted = False

    def toggle_mute(self) -> bool:
        self.muted = not self.muted
        return self.muted

    def play_pickup(self) -> None:
        pass

    def play_error(self) -> None:
        pass

    def play_success(self) -> None:
        pass

    def play_upgrade(self) -> None:
        pass

    def play_low_battery(self) -> None:
        pass

    def play_game_over(self) -> None:
        pass

    def start_hum(self) -> None:
        pass

    def stop_hum(self) -> None:
        pass


audio_controller = AudioController()
