import React from 'react';
import { MapContainer, TileLayer, Marker, useMapEvents } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import { useGeolocated } from 'react-geolocated';

function LocationMarker({ onLocationSelect }) {
  const { coords } = useGeolocated({
    positionOptions: { enableHighAccuracy: false },
    userDecisionTimeout: 5000,
  });

  useMapEvents({
    click(e) {
      onLocationSelect(e.latlng);
    },
  });

  return coords ? <Marker position={[coords.latitude, coords.longitude]} /> : null;
}

export default function MapView({ onLocationSelect }) {
  const defaultCenter = [-1.286389, 36.817223]; // Nairobi

  return (
    <MapContainer center={defaultCenter} zoom={6} style={{ height: '400px', width: '100%' }}>
      <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
      <LocationMarker onLocationSelect={onLocationSelect} />
    </MapContainer>
  );
}