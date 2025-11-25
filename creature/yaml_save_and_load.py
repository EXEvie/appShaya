import yaml

from creature.creature import Creature

def save_to_yaml(creature: Creature, yaml_file_path: str):

    saved_creatures_dict = _get_current_creatures(yaml_file_path)

    creature_yaml_dict = {
        'name': creature.name,
        'base_power': creature.base_power,
        'power': creature.base_power,
        'displayed_power': creature.base_power,
        'counters': creature.counters
    }

    saved_creatures_dict[creature.name] = creature_yaml_dict

    with open(yaml_file_path, 'w') as yaml_file:
        yaml.dump(saved_creatures_dict, yaml_file)


def read_from_yaml(yaml_file_path: str):

    saved_creatures_dict = _get_current_creatures(yaml_file_path)

    creatures_dict = {}

    for creature_name in saved_creatures_dict:
        creature = saved_creatures_dict[creature_name]
        creatures_dict[creature['name']] = Creature(
            name=creature.name,
            base_power=creature.base_power,
            power=creature.power,
            displayed_power=creature.displayed_power,
            counters=creature.counters
        )
    return creatures_dict


def _get_current_creatures(yaml_file_path: str):
    try:
        with open(yaml_file_path, 'r') as f:
            saved_creatures_dict = yaml.safe_load(f)
    except FileNotFoundError:
        saved_creatures_dict = {}

    return saved_creatures_dict