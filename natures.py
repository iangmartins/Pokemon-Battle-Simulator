NATURES = [
    "Lonely (+Atk, -Def)","Adamant (+Atk, -Sp. Atk)", "Naughty (+Atk, -Sp. Def)", "Brave (+Atk, -Speed)",
    "Bold (+Def, -Atk)", "Impish (+Def, -Sp. Atk)", "Lax (+Def, -Sp. Def)", "Relaxed (+Def, -Speed)",
    "Modest (+Sp. Atk, -Atk)", "Mild (+Sp. Atk, -Def)", "Rash (+Sp. Atk, -Sp. Def)", "Quiet (+Sp. Atk, -Speed)",
    "Calm (+Sp. Def, -Atk)", "Gentle (+Sp. Def, -Def)", "Careful (+Sp. Def, -Sp. Atk)", "Sassy (+Sp. Def, -Speed)"
    "Timid (+Speed, -Atk)", "Hasty (+Speed, -Def)", "Jolly (+Speed, -SpA)", "Naive (+Speed, -Sp. Def)"
    "Hardy (Neutral)", "Docile (Neutral)", "Bashful (Neutral)", "Quirky (Neutral)", "Serious (Neutral)"
]

def apply_nature(original_stats, nature_name):
    changed_stats = original_stats.copy()
    
    nature_table = {
        "Lonely (+Atk, -Def)": ("attack", "defense"),
        "Adamant (+Atk, -Sp. Atk)": ("attack", "special-attack"),
        "Naughty (+Atk, -Sp. Def)": ("attack", "special-defense"),
        "Brave (+Atk, -Speed)": ("attack", "speed"),
        "Bold (+Def, -Atk)": ("defense", "attack"),
        "Impish (+Def, -Sp. Atk)": ("defense", "special-attack"),
        "Lax (+Def, -Sp. Def)": ("defense", "special-defense"),
        "Relaxed (+Def, -Speed)": ("defense", "speed"),
        "Modest (+Sp. Atk, -Atk)": ("special-attack", "attack"),
        "Mild (+Sp. Atk, -Def)": ("special-attack", "defense"),
        "Rash (+Sp. Atk, -Sp. Def)": ("special-attack", "special-defense"),
        "Quiet (+Sp. Atk, -Speed)": ("special-attack", "speed"),
        "Calm (+Sp. Def, -Atk)": ("special-defense", "attack"),
        "Gentle (+Sp. Def, -Def)": ("special-defense", "defense"),
        "Careful (+Sp. Def, -Sp. Atk)": ("special-defense", "special-attack"),
        "Sassy (+Sp. Def, -Speed)": ("special-defense", "speed"),
        "Timid (+Speed, -Atk)": ("speed", "attack"),
        "Hasty (+Speed, -Def)": ("speed", "defense"),
        "Jolly (+Speed, -Sp. Atk)": ("speed", "special-attack"),
        "Naive (+Speed, -Sp. Def)": ("speed", "special-defense")
    }
    
    if nature_name in nature_table:
        positive_stats, negative_stats = nature_table[nature_name]
        
        changed_stats[positive_stats] = int(changed_stats[positive_stats] * 1.1)
        changed_stats[negative_stats] = int(changed_stats[negative_stats] * 0.9)
        
    return changed_stats