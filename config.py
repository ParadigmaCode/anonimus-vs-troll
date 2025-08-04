import configparser
import os

def load_config():
    config = configparser.ConfigParser()
    path = os.path.join(os.path.dirname(__file__), "config.ini")
    config.read(path)
    return {
        "cube_size": int(config["PLAYER"]["cube_size"]),
        "player_speed": int(config["PLAYER"]["speed"]),
        "player_bullet_speed": int(config["PLAYER"]["bullet_speed"]),
        "player_bullet_size": int(config["PLAYER"]["bullet_size"]),
        "min_enemy_count": int(config["ENEMY"]["min_count"]),
        "max_enemy_count": int(config["ENEMY"]["max_count"]),
        "enemy_speed": int(config["ENEMY"]["speed"]),
        "enemy_bullet_speed": int(config["ENEMY"]["bullet_speed"]),
        "enemy_bullet_size": int(config["ENEMY"]["bullet_size"]),
        "min_distance": int(config["ENEMY"]["min_distance"]),
        "shoot_interval": float(config["ENEMY"]["shoot_interval"]),
        "fullscreen": config.getboolean("WINDOW", "fullscreen")
    }