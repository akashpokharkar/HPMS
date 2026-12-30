from analysis import disease_count, doctor_workload


def show_charts(data):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Install matplotlib first: pip install matplotlib")
        return

    charts = [("Patients by disease", disease_count(data)),
              ("Appointments by doctor", doctor_workload(data))]
    if not any(counts for _, counts in charts):
        print("No data to plot yet.")
        return

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    for ax, (title, counts) in zip(axes, charts):
        ax.bar(list(counts.keys()), list(counts.values()))
        ax.set_title(title)
        ax.tick_params(axis="x", rotation=30)
    plt.tight_layout()
    plt.show()
