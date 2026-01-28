##Created 02/19/2025
##Paul Frank
##Loops through .aprx arcpro projects in a directory and adds a layer


import arcpy, os, shutil

ws = arcpy.env.workspace = r"C:\\Projects\\ARCGISPROJECTS\\WrightCoMO\\projects\\LO_MAPS"

#list the APRXs of the workspace folder
for root, dirs, files, in os.walk(ws):
    #take the file list and look at each file
    for f in files:
        #only look at .aprx files
        if f.endswith(".aprx"):
            #build the file path
            aprxfullpath = os.path.join(ws, f)

            #set the aprx file
            aprxfile = arcpy.mp.ArcGISProject(aprxfullpath)
            print("changing " + aprxfullpath)

            #set the map
            mp = aprxfile.listMaps("Layers1")[0]

            #set the layer and remove it
            layer_name = "MoDOT_hwys_county_rds"

            #####this setion could see if the layer exists if necessary
##            if arcpy.Exists(layer_name):
##                print("layer exists")
##                lyr = mp.listLayers(layer_name)[0]
##                print("changing " + aprxfullpath)
                 # Remove the layer

            lyr = mp.listLayers(layer_name)[0]
            mp.removeLayer(lyr)

            #save aprx file
            aprxfile.save()
            print("finshed adding layer to " + aprxfullpath)
            del aprxfile

##            lyrx1 = arcpy.mp.LayerFile(r"C:\Projects\StateData\MoDOT_hwys_county_rds.lyrx")
##            # add the layer
##            mp.addLayer(lyrx1)
