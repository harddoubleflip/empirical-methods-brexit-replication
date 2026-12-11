"""Reproduce Figure 5: Leave vote shares and NUTS-1/NUTS-2 boundaries.

Run beside Replication_DB_Regional.dta. Requires pandas, geopandas,
matplotlib and an internet connection to retrieve Eurostat boundaries.
"""
from pathlib import Path
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parent

# Load regional replication data
votes = pd.read_stata(ROOT / "Replication_DB_Regional.dta")

# Load historical NUTS-3 boundaries from Eurostat
url = (
    "https://gisco-services.ec.europa.eu/distribution/"
    "v2/nuts/geojson/NUTS_RG_10M_2013_3035_LEVL_3.geojson"
)
regions = gpd.read_file(url)

# Keep Great Britain
ids = regions["NUTS_ID"]
regions = regions.loc[
    ids.str.startswith("UK") & ~ids.str.startswith(("UKN", "UKZ"))
].copy()
regions = regions.to_crs(epsg=3035)

# Merge geographical and voting data
geo = regions.merge(
    votes[["nuts3", "leave_share"]],
    left_on="NUTS_ID", right_on="nuts3", how="left",
    validate="one_to_one"
)

# Construct NUTS-1 and NUTS-2 boundaries
geo["nuts1"] = geo["NUTS_ID"].str[:3]
geo["nuts2"] = geo["NUTS_ID"].str[:4]
nuts1 = geo[["nuts1", "geometry"]].dissolve(by="nuts1")
nuts2 = geo[["nuts2", "geometry"]].dissolve(by="nuts2")

# Figure configuration
cmap = "Blues"
norm = Normalize(vmin=20, vmax=75)
ink = "#183345"
fig, axes = plt.subplots(1, 2, figsize=(8, 8.5))
fig.subplots_adjust(left=0.025, right=0.975, top=0.85,
                    bottom=0.20, wspace=0.08)
fig.suptitle("Leave vote share in the 2016 EU referendum",
             fontsize=16, fontweight="bold", color=ink, y=0.97)
fig.text(0.5, 0.92,
         f"NUTS-3 observations · Great Britain · {len(votes)} regions",
         ha="center", color="#40566b", fontsize=10)
xmin, ymin, xmax, ymax = geo.total_bounds

# Generate both maps
for level, ax, outline in zip((1, 2), axes, (nuts1, nuts2)):
    geo.plot(column="leave_share", cmap=cmap, norm=norm, ax=ax,
             edgecolor="white", linewidth=0.25,
             missing_kwds={"color": "lightgrey", "edgecolor": "white"})
    outline.boundary.plot(ax=ax, color=ink,
                          linewidth={1: 1.2, 2: 0.85}[level])
    ax.set_title(f"NUTS-{level} boundaries", fontsize=13,
                 fontweight="bold", color=ink)
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.set_aspect("equal")
    ax.set_axis_off()

# Shared color scale
cax = fig.add_axes([0.20, 0.13, 0.60, 0.018])
cbar = fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), cax=cax,
                    orientation="horizontal", ticks=[20, 30, 40, 50, 60, 70, 75])
cbar.set_label("Leave vote share (%)")
cbar.outline.set_visible(False)

# Missing region legend
fig.legend(handles=[Patch(facecolor="lightgrey", edgecolor=ink,
                          label="Not in sample (Milton Keynes)")],
           loc="lower center", bbox_to_anchor=(0.5, 0.055), frameon=False)

# Source attribution
fig.text(0.5, 0.025,
         "Sources: Colantone & Stanig (2018), regional replication data;\n"
         "Eurostat GISCO, NUTS 2013 (1:10M). © EuroGeographics.",
         ha="center", fontsize=8, color="#40566b")

# Export Figure 5
fig.savefig(ROOT / "figure5_map.png", dpi=300,
            bbox_inches="tight", facecolor="white")
plt.show()
