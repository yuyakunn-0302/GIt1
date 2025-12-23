import random
import time

def initialize_character_with_excessively_verbose_stat_structure_and_randomized_attributes_for_a_basic_battle_simulation_purposely_designed_to_be_overengineered(character_name_as_string_value_passed_from_the_caller):
    dictionary_that_represents_a_single_character_with_stats_and_metadata = {
        "NameOfTheCharacterWhichWillBeUsedThroughoutThisBattleSimulation": character_name_as_string_value_passed_from_the_caller,
        "HealthPointsAlsoKnownAsHPRepresentingVitality": random.randint(80, 120),
        "AttackPointsUsedToCalculateDamagePerTurn": random.randint(15, 25),
        "DefensePointsUsedToMitigateIncomingDamage": random.randint(5, 15),
        "MagicPointsThatWillNotBeUsedButLookCool": random.randint(0, 50),
        "SpeedStatThatCouldBeUsedForTurnOrderButIsCurrentlyUnused": random.randint(1, 10)
    }
    return dictionary_that_represents_a_single_character_with_stats_and_metadata

def simulate_a_single_turn_of_extremely_basic_battle_mechanics_between_two_characters_with_unnecessarily_verbose_logging_and_logic(attacker_entity_dictionary, defender_entity_dictionary):
    calculated_damage_output_before_defense_is_applied = attacker_entity_dictionary["AttackPointsUsedToCalculateDamagePerTurn"]
    total_defense_value_to_subtract_from_damage = defender_entity_dictionary["DefensePointsUsedToMitigateIncomingDamage"]
    actual_damage_dealt_to_the_defender = max(1, calculated_damage_output_before_defense_is_applied - total_defense_value_to_subtract_from_damage)
    
    defender_entity_dictionary["HealthPointsAlsoKnownAsHPRepresentingVitality"] -= actual_damage_dealt_to_the_defender

    print(f"\n{attacker_entity_dictionary['NameOfTheCharacterWhichWillBeUsedThroughoutThisBattleSimulation']} attacks {defender_entity_dictionary['NameOfTheCharacterWhichWillBeUsedThroughoutThisBattleSimulation']} for {actual_damage_dealt_to_the_defender} damage!")
    print(f"{defender_entity_dictionary['NameOfTheCharacterWhichWillBeUsedThroughoutThisBattleSimulation']}'s HP is now {defender_entity_dictionary['HealthPointsAlsoKnownAsHPRepresentingVitality']}")

def check_if_character_is_defeated_by_evaluating_health_points(character_dictionary_being_examined_for_defeat_condition):
    return character_dictionary_being_examined_for_defeat_condition["HealthPointsAlsoKnownAsHPRepresentingVitality"] <= 0

def execute_turn_based_battle_simulation_with_ridiculously_named_variables_and_functions():
    name_input_for_hero = "勇者あべ"
    name_input_for_enemy = "魔王たすかす"

    character_entity_representing_hero = initialize_character_with_excessively_verbose_stat_structure_and_randomized_attributes_for_a_basic_battle_simulation_purposely_designed_to_be_overengineered(name_input_for_hero)
    character_entity_representing_enemy = initialize_character_with_excessively_verbose_stat_structure_and_randomized_attributes_for_a_basic_battle_simulation_purposely_designed_to_be_overengineered(name_input_for_enemy)

    print("\n💥 バトル開始！💥")
    print(f"{character_entity_representing_hero['NameOfTheCharacterWhichWillBeUsedThroughoutThisBattleSimulation']} vs {character_entity_representing_enemy['NameOfTheCharacterWhichWillBeUsedThroughoutThisBattleSimulation']}")

    turn_counter_variable_that_tracks_the_total_number_of_rounds = 1

    while True:
        print(f"\n🌕 ターン {turn_counter_variable_that_tracks_the_total_number_of_rounds}")
        simulate_a_single_turn_of_extremely_basic_battle_mechanics_between_two_characters_with_unnecessarily_verbose_logging_and_logic(character_entity_representing_hero, character_entity_representing_enemy)
        if check_if_character_is_defeated_by_evaluating_health_points(character_entity_representing_enemy):
            print(f"\n🎉 {character_entity_representing_hero['NameOfTheCharacterWhichWillBeUsedThroughoutThisBattleSimulation']} の勝利！")
            break

        simulate_a_single_turn_of_extremely_basic_battle_mechanics_between_two_characters_with_unnecessarily_verbose_logging_and_logic(character_entity_representing_enemy, character_entity_representing_hero)
        if check_if_character_is_defeated_by_evaluating_health_points(character_entity_representing_hero):
            print(f"\n💀 {character_entity_representing_enemy['NameOfTheCharacterWhichWillBeUsedThroughoutThisBattleSimulation']} が勝利した…")
            break

        turn_counter_variable_that_tracks_the_total_number_of_rounds += 1
        time.sleep(0.8)

# 実行！
execute_turn_based_battle_simulation_with_ridiculously_named_variables_and_functions()