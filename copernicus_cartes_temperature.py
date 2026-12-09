# -*- coding: utf-8 -*-
"""
Created on Wed Oct 27 20:55:22 2021

@author: nicol
"""

import xarray as xr
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as cr
import cartopy.feature as cf

#données in situ
data1 = xr.open_dataset("temperatute_in_situ_mediterranee.nc",decode_times = True)
#données satellite
data2 = xr.open_dataset("temperature_satellite_mediterranee.nc",decode_times = True)-273.15
#données modèle numérique(j'ai soustrait par 273,15 car les valeurs sont exprimées en Kelvin dans le fichier)
data3 = xr.open_dataset("temperature_modele_numerique_mediterranee.nc",decode_times = True)

profondeur_data1 = data1["depth"]
lat_data1 = data1["latitude"][:]
lon_data1 = data1["longitude"][:]
t_data1 = data1["time"][0]
T1 = data1["TEMP"][0,0,:,:]
Tmin1 = np.nanmin(T1)
Tmax1 = np.nanmax(T1)
val1 = np.linspace(Tmin1,Tmax1,200)

lat_data2 = data2["lat"][:]
lon_data2 = data2["lon"][:]
t_data2 = data2["time"][0]
T2 = data2["analysed_sst"][0,:,:]
Tmin2 = np.nanmin(T2)
Tmax2 = np.nanmax(T2)
val2 = np.linspace(Tmin2,Tmax2,200)

profondeur_data3 = data3["depth"]
lat_data3 = data3["latitude"][:]
lon_data3 = data3["longitude"][:]
t_data3 = data3["time"][0]
T3 = data3["thetao"][0,0,:,:]
Tmin3 = np.nanmin(T3)
Tmax3 = np.nanmax(T3)
val3 = np.linspace(Tmin3,Tmax3,200)


fig1 = plt.figure(figsize=(22,12))

#REPRESENTATION IN SITU
ax1 = plt.subplot(3,1,1,projection=cr.PlateCarree())
contour1 = plt.contour(lon_data1,lat_data1,T1,val1,transform=cr.PlateCarree(),cmap="jet")
code_couleur_temperature1 = plt.colorbar(contour1)
code_couleur_temperature1.ax.set_title("°C")
ax1.add_feature(cf.LAKES)
ax1.add_feature(cf.RIVERS)
ax1.add_feature(cf.LAND)
ax1.add_feature(cf.COASTLINE)
ax1.add_feature(cf.BORDERS,linestyle="dotted")
ax1.gridlines(draw_labels=True,dms=True,x_inline=False,y_inline=False)
plt.title("Mesure in situ de la température de surface (en °c) en Méditerranée le 15 Septembre 2019",fontsize=13,weight="bold")

#REPRESENTATION SATELLITE
ax2 = plt.subplot(3,1,2,projection=cr.PlateCarree())
contour2 = plt.contour(lon_data2,lat_data2,T2,val2,transform=cr.PlateCarree(),cmap="jet")
code_couleur_temperature2 = plt.colorbar(contour2)
code_couleur_temperature2.ax.set_title("°C")
ax2.add_feature(cf.LAKES)
ax2.add_feature(cf.RIVERS)
ax2.add_feature(cf.LAND)
ax2.add_feature(cf.COASTLINE)
ax2.add_feature(cf.BORDERS,linestyle="dotted")
ax2.gridlines(draw_labels=True,dms=True,x_inline=False,y_inline=False)
plt.title("Mesure satellite température de surface (en °c) en Méditerranée le 15 Septembre 2019",fontsize=13,weight="bold")

#REPRESENTATION MODELE NUMERIQUE
ax3 = plt.subplot(3,1,3,projection=cr.PlateCarree())
contour3 = plt.contour(lon_data3,lat_data3,T3,val3,transform=cr.PlateCarree(),cmap="jet")
code_couleur_temperature3 = plt.colorbar(contour3)
code_couleur_temperature3.ax.set_title("°C")
ax3.add_feature(cf.LAKES)
ax3.add_feature(cf.RIVERS)
ax3.add_feature(cf.LAND)
ax3.add_feature(cf.COASTLINE)
ax3.add_feature(cf.BORDERS,linestyle="dotted")
ax3.gridlines(draw_labels=True,dms=True,x_inline=False,y_inline=False)
plt.title("Modèle numérique température de surface (en °c) en Méditerranée le 15 Septembre 2019",fontsize=13,weight="bold")

plt.gcf().subplots_adjust(wspace=0.3,hspace=0.5)