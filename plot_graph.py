import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def plot(x, y, xlabel, ylabel, title):
    plt.figure(figsize=(15, 6))

    plt.plot(
        x,
        y,
        marker='o',
        markersize=3,
        linewidth=1.5,
        label='Temperature'
    )

    plt.title(title, fontsize=16)
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)

    plt.gca().xaxis.set_major_locator(
        mdates.HourLocator(interval=6)
    )

    plt.gca().xaxis.set_major_formatter(
        mdates.DateFormatter('%d %b %H:%M')
    )

    plt.xticks(rotation=45)

    plt.grid(which='major', alpha=0.5)
    plt.minorticks_on()
    plt.grid(which='minor', alpha=0.15)

    plt.legend()
    plt.tight_layout()
    plt.show()