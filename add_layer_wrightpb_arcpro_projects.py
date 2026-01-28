##Created 02/19/2025
##Paul Frank
##Loops through .aprx arcpro projects in a directory and adds a layer


import arcpy, os, shutil

ws = arcpy.env.workspace = r"C:\\Projects\\ARCGISPROJECTS\\WrightCoMO\\projects\\LO_MAPS"

#list the APRXs of the folder by looping through .aprx files - separate the files and dirs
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
            #set the layer
            lyrx1 = arcpy.mp.LayerFile(r"C:\Projects\StateData\MoDOT_hwys_county_rds.lyrx")
            # add the layer
            mp.addLayer(lyrx1)
            #save aprx file
            aprxfile.save()
            print("finshed adding layer to " + aprxfullpath)
            del aprxfile

