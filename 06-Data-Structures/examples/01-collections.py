"""Core Python collection examples."""
readings = [12.4, 15.1, 9.8]
readings.append(13.2)
print("Readings:", readings)
print("First two:", readings[:2])
sample = {"id": "S-101", "value": readings[0], "unit": "example"}
print("Sample ID:", sample.get("id"))
planned = {"A", "B", "C"}
completed = {"B", "C", "D"}
print("Completed planned items:", planned & completed)
