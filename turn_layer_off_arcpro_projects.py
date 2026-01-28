##Created 02/19/2025
##Paul Frank
##Loops through .aprx arcpro projects in a directory and turns off a layer


import arcpy, os, shutil

ws = arcpy.env.workspace = r"C:\\Projects\\ARCGISPROJECTS\\WrightCoMO\\projects\\LO_MAPS"

#list the APRXs of the workspace folder
for root, dirs, files, in os.walk(ws):
    #take the file list and look at each file
    for f in files:
        #only look at .aprx files
        if f.endswith(".aprx"):
            #build the file pathfile
            aprxfullpath = os.path.join(ws, f)
            #copy the file for backup
            copypath = ws + "\\copy" + f            
            shutil.copyfile(aprxfullpath, copypath)
            print("Copied aprx")

            #set the aprx file
            aprxfile = arcpy.mp.ArcGISProject(aprxfullpath)
            #set the map
            mp = aprxfile.listMaps("Layers1")[0]
            print("changing " + aprxfullpath)
            #turn off the layer
            gl = mp.listLayers("Graphics Layer")[0]
            gl.visible = False
            #save aprx file
            aprxfile.save()
            print("Turned off Graphics Layer in " + aprxfullpath)
