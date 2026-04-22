import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import math
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# ---------------- PREDEFINED STOPS ----------------
PREDEFINED_STOPS = {
    "Anna Nagar": (13.0850, 80.2101),
    "Chennai Central": (13.0827, 80.2707),
    "Tidel Park": (12.9890, 80.2500),
    "Tambaram": (12.9249, 80.1000),
    "Mogappair": (13.0837, 80.1750),
    "Villivakkam": (13.1086, 80.2061),
    "Poonamallee": (13.0475, 80.0946),
    "Chromepet": (12.9516, 80.1462),
    "Besant Nagar": (13.0003, 80.2668),
    "Anna University": (13.0109, 80.2337),
    "Velachery": (12.9750, 80.2200),
    "Adyar": (13.0067, 80.2570),
    "Guindy": (13.0100, 80.2209),
    "T Nagar": (13.0418, 80.2341),
    "Porur": (13.0380, 80.1565)
}

# ---------------- TRAFFIC ----------------
TRAFFIC_MODES = {
    "Peak": 20,
    "Normal": 30,
    "Night": 45
}

# ---------------- DB ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="bus_route"
)
cursor = conn.cursor()

# ---------------- FETCH ----------------
def fetch_stops():
    cursor.execute("SELECT name, latitude, longitude FROM stops_2")
    return cursor.fetchall()

# ---------------- ADD STOP ----------------
def add_stop():
    name = selected_stop.get()

    if name in PREDEFINED_STOPS:
        lat, lon = PREDEFINED_STOPS[name]

        cursor.execute(
            "INSERT INTO stops_2 (name, latitude, longitude) VALUES (%s, %s, %s)",
            (name, lat, lon)
        )
        conn.commit()

        messagebox.showinfo("Success", f"{name} Added!")
    else:
        messagebox.showerror("Error", "Select a valid stop")

# ---------------- HAVERSINE ----------------
def distance(p1, p2):
    R = 6371

    lat1, lon1 = math.radians(p1[0]), math.radians(p1[1])
    lat2, lon2 = math.radians(p2[0]), math.radians(p2[1])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

    return R * c

# ---------------- TIME ----------------
def calculate_time(distance_km, speed=30, stop_delay=2, stops=1):
    travel_time = (distance_km / speed) * 60
    delay = stop_delay * stops
    return travel_time + delay

# ---------------- TSP ----------------
def tsp_greedy(points):
    n = len(points)
    visited = [False]*n
    path = [0]
    visited[0] = True
    total = 0

    for _ in range(n-1):
        last = path[-1]
        min_dist = float('inf')
        next_node = None

        for i in range(n):
            if not visited[i]:
                d = distance(points[last], points[i])
                if d < min_dist:
                    min_dist = d
                    next_node = i

        path.append(next_node)
        visited[next_node] = True
        total += min_dist

    path.append(0)
    total += distance(points[path[-2]], points[0])

    return path, total

# ---------------- CLUSTER ----------------
def cluster_stops(stops, k):
    coords = [(s[1], s[2]) for s in stops]
    kmeans = KMeans(n_clusters=k, random_state=0).fit(coords)

    clusters = [[] for _ in range(k)]
    for i, label in enumerate(kmeans.labels_):
        clusters[label].append(stops[i])

    return clusters

# ---------------- NEW: CLUSTER VISUALIZATION ----------------
def show_cluster_plot(stops, k):
    coords = [(s[1], s[2]) for s in stops]

    kmeans = KMeans(n_clusters=k, random_state=0).fit(coords)
    labels = kmeans.labels_

    x = [c[1] for c in coords]  # longitude
    y = [c[0] for c in coords]  # latitude

    plt.figure()
    plt.scatter(x, y, c=labels)

    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("K-Means Clustering of Bus Stops")

    plt.show()

# ---------------- CAPACITY ----------------
BUS_CAPACITY = 15

def enforce_capacity(clusters):
    adjusted = []
    for cluster in clusters:
        for i in range(0, len(cluster), BUS_CAPACITY):
            adjusted.append(cluster[i:i+BUS_CAPACITY])
    return adjusted

# ---------------- ROUTE VISUAL ----------------
def plot_routes(clusters):
    plt.figure(figsize=(10,7))
    plt.title("Bus Route Map")

    for idx, cluster in enumerate(clusters):
        points = [(s[1], s[2]) for s in cluster]
        names = [s[0] for s in cluster]

        if len(points) < 2:
            continue

        path, _ = tsp_greedy(points)

        x = [points[i][1] for i in path]
        y = [points[i][0] for i in path]

        plt.plot(x, y, marker='o', label=f'Bus {idx+1}')

        for i, name in enumerate(names):
            plt.text(points[i][1], points[i][0], name, fontsize=7)

    plt.legend()
    plt.grid(True)
    plt.show()

# ---------------- MAIN ----------------
def run_system():
    stops = fetch_stops()

    if not stops:
        messagebox.showerror("Error", "No data found!")
        return

    total_stops = len(stops)
    recommended = math.ceil(total_stops / BUS_CAPACITY)

    try:
        k = int(cluster_entry.get())
    except:
        messagebox.showerror("Error", "Enter valid buses")
        return

    # 🔥 NEW: SHOW CLUSTER VISUALIZATION
    show_cluster_plot(stops, k)

    speed = TRAFFIC_MODES.get(traffic_mode.get(), 30)

    clusters = enforce_capacity(cluster_stops(stops, k))

    total_distance = 0
    total_time = 0

    for cluster in clusters:
        points = [(s[1], s[2]) for s in cluster]

        if len(points) < 2:
            continue

        path, dist = tsp_greedy(points)
        total_distance += dist
        total_time += calculate_time(dist, speed, len(cluster))

    plot_routes(clusters)

    result_text.set(
        f"Total Stops: {total_stops}\n"
        f"Recommended Buses: {recommended}\n"
        f"Distance: {total_distance:.2f} km\n"
        f"Time: {total_time:.2f} mins\n"
        f"Buses Used: {len(clusters)}"
    )

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Smart Bus Routing System")
root.geometry("750x650")
root.configure(bg="#e9eef3")

header = tk.Frame(root, bg="#1f2937", height=60)
header.pack(fill="x")

tk.Label(
    header,
    text="🚌 Smart Bus Route Optimizer",
    bg="#1f2937",
    fg="white",
    font=("Segoe UI", 16, "bold")
).pack(pady=15)

container = tk.Frame(root, bg="#e9eef3")
container.pack(pady=20, padx=20, fill="both", expand=True)

def create_card(parent, title):
    frame = tk.Frame(parent, bg="white")
    frame.pack(pady=10, fill="x")

    tk.Label(frame, text=title, bg="white",
             font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=15, pady=10)

    return frame

card1 = create_card(container, "📍 Add Stop")

selected_stop = tk.StringVar()
dropdown = ttk.Combobox(card1, textvariable=selected_stop)
dropdown['values'] = list(PREDEFINED_STOPS.keys())
dropdown.pack(padx=15, pady=5)

tk.Button(card1, text="Add Stop", command=add_stop,
          bg="#2563eb", fg="white").pack(pady=10)

card2 = create_card(container, "⚙️ Route Settings")

tk.Label(card2, text="Number of Buses", bg="white").pack(anchor="w", padx=15)

cluster_entry = tk.Entry(card2)
cluster_entry.pack(padx=15, pady=5)
cluster_entry.insert(0, "3")

tk.Label(card2, text="Traffic Mode", bg="white").pack(anchor="w", padx=15)

traffic_mode = tk.StringVar()
traffic_dropdown = ttk.Combobox(card2, textvariable=traffic_mode)
traffic_dropdown['values'] = list(TRAFFIC_MODES.keys())
traffic_dropdown.pack(padx=15, pady=5)
traffic_dropdown.set("Normal")

tk.Button(card2, text="🚀 Optimize Routes",
          command=run_system,
          bg="#16a34a", fg="white").pack(pady=15)

card3 = create_card(container, "📊 Results")

result_text = tk.StringVar()

tk.Label(card3, textvariable=result_text,
         bg="white", font=("Consolas", 10)).pack(padx=15, pady=10)

root.mainloop()