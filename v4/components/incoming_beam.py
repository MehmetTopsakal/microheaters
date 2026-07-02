import FreeCAD as App
import Part

# Create a new document
doc = App.newDocument("RectangularBar")

# Dimensions (mm)
width = 2
height = 2
length = 1000

# Create the rectangular bar
bar = Part.makeBox(length, width, height)

# Add it to the document
obj = doc.addObject("Part::Feature", "RectangularBar")
obj.Shape = bar

# Recompute the document
doc.recompute()

# Fit the view (if running in FreeCAD GUI)
try:
    import FreeCADGui as Gui
    Gui.ActiveDocument.ActiveView.fitAll()
except:
    pass


doc.saveAs('incoming_beam.FCStd')

