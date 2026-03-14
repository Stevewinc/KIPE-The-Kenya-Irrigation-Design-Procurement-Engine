def validate_cwr_input(data):
    required = ['crop', 'planting_date', 'latitude', 'longitude', 'soil_type']
    for field in required:
        if field not in data:
            raise ValueError(f"Missing field: {field}")
    
    lat = data['latitude']
    lon = data['longitude']
    if not (-90 <= lat <= 90):
        raise ValueError("Latitude must be between -90 and 90")
    if not (-180 <= lon <= 180):
        raise ValueError("Longitude must be between -180 and 180")
    
    # Validate soil type
    valid_soils = ['sandy', 'loamy', 'clay', 'silty']
    if data['soil_type'] not in valid_soils:
        raise ValueError(f"Soil type must be one of {valid_soils}")