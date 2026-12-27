# Lakat Bobon

A Python console app that finds a route between two places in **Bobon, Northern Samar, Philippines**, using Breadth-First Search (BFS) or Depth-First Search (DFS).

**Team:** Vanessa Capoquian, Rupha Lopega, Kurt Tulin, Janno Sevillana, Benedict Villezar. See [CONTRIBUTIONS.md](CONTRIBUTIONS.md).

## How to run

You need Python 3.8 or newer. There is nothing else to install. Keep all the files in one folder, then run:

```
python main.py
```

On some devices the command is `python3 main.py`.

You can choose a place by its number, its name, or part of its name. For example, `plaza` finds Bobon Plaza.

## Files

| File | Purpose |
|---|---|
| `main.py` | Menus, user input and output |
| `town_map.py` | The graph and the place search |
| `bfs.py` | Breadth-First Search |
| `dfs.py` | Depth-First Search |
| `bobon_map.json` | Places and paths |
| `test_app.py` | Automated tests |
| `CONTRIBUTIONS.md` | Each member's contributions |

## The map

The map has 28 places and 46 paths. It covers all 18 barangays of Bobon, 9 landmarks and resorts, and Biri Island.

```mermaid
graph TD
    n1["Bobon Municipal Hall"]
    n2["Holy Name of Jesus Parish Church"]
    n3["Bobon Plaza"]
    n4["Bobon Public Market"]
    n5["Bobon Central Elementary School"]
    n6["ETBMSF High School"]
    n7["Asia College"]
    n8["Binang and Cadio Resort"]
    n9["Bobon Beach Resort"]
    n10["Gen. Lucban"]
    n11["San Juan"]
    n12["Santa Clara"]
    n13["Magsaysay"]
    n14["Salvacion"]
    n15["San Isidro"]
    n16["Dancalan"]
    n17["Arellano"]
    n18["Somoroy"]
    n19["Balat-balud"]
    n20["Quezon"]
    n21["Calantiao"]
    n22["Jose P. Laurel"]
    n23["Jose Abad Santos"]
    n24["Acerida"]
    n25["Trojello"]
    n26["E. Duran"]
    n27["Santander"]
    n28["Biri Island"]
    n1 --- n2
    n1 --- n3
    n1 --- n10
    n2 --- n3
    n2 --- n5
    n3 --- n4
    n4 --- n11
    n5 --- n12
    n6 --- n12
    n6 --- n7
    n7 --- n12
    n8 --- n15
    n8 --- n9
    n9 --- n16
    n10 --- n11
    n10 --- n12
    n11 --- n12
    n11 --- n13
    n11 --- n14
    n12 --- n13
    n13 --- n14
    n13 --- n17
    n14 --- n15
    n15 --- n16
    n15 --- n19
    n15 --- n20
    n15 --- n21
    n16 --- n21
    n17 --- n19
    n17 --- n18
    n18 --- n19
    n18 --- n20
    n19 --- n20
    n20 --- n21
    n20 --- n22
    n21 --- n22
    n21 --- n23
    n22 --- n23
    n22 --- n24
    n23 --- n24
    n23 --- n25
    n23 --- n26
    n24 --- n25
    n25 --- n26
    n25 --- n27
    n26 --- n27
```

**Assumptions**

- This is a simplified map, not a road map for real navigation.
- Two barangays are connected if they share a border according to [PhilAtlas](https://www.philatlas.com/visayas/r08/northern-samar/bobon.html). A direct road between them may not exist.
- Landmarks are connected to nearby places based on their positions on Google Maps.
- We assume the two resorts are connected along the coast.
- All paths are two-way and have equal cost. Distance is not modeled.
- Biri Island is a separate municipality that was once part of Bobon. It is across the sea and the map has no boat trips, so it has no paths. It is used to show a search with no route.

## Graph representation

The graph is undirected and unweighted. `TownMap` stores it as an adjacency list, a dictionary that gives the connected places for each place:

```python
{
    "Salvacion": ["San Juan", "Magsaysay", "San Isidro"],
    "Biri Island": []
}
```

In `bobon_map.json`, each path is written only once. `TownMap` adds it in both directions.

## The algorithms

**BFS (`bfs.py`)** uses a queue. It checks every place one step away, then every place two steps away, and so on. It records which place each new place was reached from. When it reaches the destination, it follows those records back to the start. Because it goes level by level, its route has the fewest steps.

**DFS (`dfs.py`)** uses recursion. It moves to an unvisited connected place and keeps going deeper. At a dead end, it removes the last place from the route and tries another path. Its route is valid but may not be the shortest.

Both remember visited places, so they never loop forever. If no places are left to check, there is no route.

## Example output

The place list is left out to keep the examples short.

**BFS**

```
Starting point: municipal
   = Bobon Municipal Hall
Destination: quezon
   = Quezon

Choose an algorithm:
  1. BFS (fewest steps)
  2. DFS (explores deep first)
> 1

====================================
ROUTE FOUND (BFS)

Bobon Municipal Hall -> Gen. Lucban -> San Juan -> Salvacion -> San Isidro -> Quezon

Steps: 5
Places checked: 19
====================================
```

**DFS, same places**

```
====================================
ROUTE FOUND (DFS)

Bobon Municipal Hall -> Holy Name of Jesus Parish Church -> Bobon Plaza -> Bobon Public Market -> San Juan -> Gen. Lucban -> Santa Clara -> Magsaysay -> Salvacion -> San Isidro -> Binang and Cadio Resort -> Bobon Beach Resort -> Dancalan -> Calantiao -> Quezon

Steps: 14
Places checked: 18
====================================
```

**Unknown location, then no route**

```
Starting point: Manila
   Unknown location: "Manila". Try a number or name on the list.
Starting point: plaza
   = Bobon Plaza
Destination: biri
   = Biri Island

Choose an algorithm:
  1. BFS (fewest steps)
  2. DFS (explores deep first)
> 1

====================================
NO ROUTE from Bobon Plaza to Biri Island.
These places are not connected on the map.
Places checked: 27
====================================
```

## Testing

```
python -m unittest -v
```

The tests run both algorithms on every pair of places. They check that each route starts and ends correctly, follows real paths on the map, and repeats no place. They compare BFS with a separate fewest-steps calculation, and check that Biri Island has no route. They also test the place search and reject a map with a bad path.

## Sources

- Barangays and borders: [PhilAtlas](https://www.philatlas.com/visayas/r08/northern-samar/bobon.html)
- Landmark positions: Google Maps
- History of Biri: [Wikipedia, Bobon](https://en.wikipedia.org/wiki/Bobon)
