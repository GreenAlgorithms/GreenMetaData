import yaml

def parse_yaml_to_form_data(yaml_content):
    """
    Parses the GreenMetaData YAML content and returns a flat dictionary 
    matching the form field names.
    """
    try:
        data = yaml.safe_load(yaml_content)
        form_data = {}

        if not data:
            return form_data

        # Basic Info
        form_data['title'] = data.get('title', '')
        form_data['description'] = data.get('description', '')
        if 'keywords' in data:
            form_data['keywords'] = ', '.join(data['keywords'])
        form_data['repository_url'] = data.get('repository', '')

        # Computing
        computing = data.get('Computing', {})
        if not computing:
            return form_data

        # Embodied
        embodied = computing.get('Embodied', {})
        
        # Mapping for Embodied fields (YAML key -> Form field prefix)
        embodied_map = {
            'Carbon footprint': 'carbon_footprint',
            'Depletion of Abiotic Resources (Minerals, Metals)': 'depletion_abiotic',
            'Particule Matter Emissions': 'particulate_matter',
            'Acidification potential': 'acidification_potential',
            'Ionising Radiation Related to Human Health': 'ionising_radiation',
            'Photochemical Ozone Formation': 'photochemical_ozone',
            'Abiotic Depletion Potential (Fossil Fuels)': 'abiotic_depletion_fossil',
            'Freshwater Eco-Toxicity Potential': 'freshwater_ecotoxicity'
        }

        for yaml_key, form_prefix in embodied_map.items():
            section = embodied.get(yaml_key, {})
            # Handle different value keys based on the section
            value_key = next((k for k in section.keys() if k.startswith('Value')), None)
            
            if value_key:
                form_data[form_prefix] = section.get(value_key, '')
                form_data[f'{form_prefix}_source'] = section.get('Source and method', '')

        # Operational
        operational = computing.get('Operational', {})
        
        # Impact Values
        impact_values = operational.get('Impact values', {})
        form_data['energy_consumption'] = impact_values.get('Energy consumption (in kWh)', '')
        form_data['operational-carbon_footprint'] = impact_values.get('Carbon footprint (in gCO2e)', '')
        form_data['water_consumption'] = impact_values.get('Water consumption (in liters)', '')

        # Methods and Scope
        methods = operational.get('Methods and scope', {})
        
        # Boundaries
        form_data['software_boundaries[]'] = methods.get('Software boundaries', {}).get('Stages included', [])
        form_data['tool_stages[]'] = methods.get('Tool stages', {}).get('Stages included', [])
        
        hardware = methods.get('Hardware boundaries', {})
        form_data['hardware_boundaries[]'] = hardware.get('Components included', [])
        form_data['details_of_hardware'] = hardware.get('Details on hardware used', '')

        # Infrastructure
        infra = methods.get('Infrastructure', {})
        form_data['infrastructure_elements[]'] = infra.get('Elements included', [])
        
        pue = infra.get('Power Usage Effectiveness (PUE)', {})
        form_data['pue_value'] = pue.get('Value', '')
        form_data['pue_method'] = pue.get('Estimation method used', '')

        wue = infra.get('Water usage effectiveness', {})
        form_data['wue_value'] = wue.get('Value (in L/kWh)', '')
        form_data['wue_method'] = wue.get('Estimation method used', '')

        # Electricity Carbon Intensity
        eci = methods.get('Electricity carbon intensity', {})
        form_data['electrical_carbon_intensity'] = eci.get('Value (in gCO2e/kWh)', '')
        form_data['electrical_carbon_intensity_source'] = eci.get('Source', '')

        return form_data

    except Exception as e:
        print(f"Error parsing YAML: {e}")
        return {}
