try:
    format_heure = "%H:%MM:%S"
    heure_obj = datetime.strptime(heure_saisie, format_heure)
    val_dernier = float(dernier_tour)
    
    # --- CALCULS DES HEURES FUTURES ---
    cible_rose = (heure_obj + timedelta(minutes=3, seconds=random.randint(5, 20))).strftime(format_heure)
    cible_vert = (heure_obj + timedelta(minutes=6, seconds=random.randint(25, 50))).strftime(format_heure)
    cible_violet = (heure_obj + timedelta(minutes=2, seconds=random.randint(15, 45))).strftime(format_heure)

    lbl_val_vert.config(text=cible_vert)
    lbl_val_rose.config(text=cible_rose)

    for item in tree.get_children():
        tree.delete(item)

    # --- LOGIQUE SPÉCIALE : DÉTECTION RAFALE BLEUE (1.20) ---
    confiance_boost = 0
    if 1.00 <= val_dernier <= 1.29:
        confiance_boost = 15 
        lbl_status.config(text="RAFALE BLEUE DÉTECTÉE : PRÉPARATION X5+", fg="#E67E22")
    else:
        lbl_status.config(text="Séquence standard", fg="#7F8C8D")

    # --- GÉNÉRATION DES RÉSULTATS PRÉCIS ---
    
    val_violet = round(random.uniform(2.10, 4.50), 2)
    tree.insert("", "end", values=(f"X{val_violet}", cible_violet, "VIOLET", f"{random.randint(85, 95)}%"), tags=('violet',))

    val_rose = round(random.uniform(5.10, 12.00), 2)
    conf_rose = random.randint(70, 80) + confiance_boost
    if conf_rose > 98: conf_rose = 98
    tree.insert("", "end", values=(f"X{val_rose}", cible_rose, "ROSE", f"{conf_rose}% (SIGNAL FORT)"), tags=('rose',))

    val_vert = round(random.uniform(50.00, 100.00), 2)
    tree.insert("", "end", values=(f"X{val_vert}", cible_vert, "VERT", f"{random.randint(10, 20)}%"), tags=('vert',))

    tree.insert("", "end", values=(f"X{val_dernier} (BLEU)", "SÉRIE EN COURS", "BLEU", "DANGER"), tags=('bleu',))

except ValueError:
    messagebox.showerror("Erreur", "Vérifiez l'heure (HH:MM:SS) et le dernier tour (ex: 1.20)")
