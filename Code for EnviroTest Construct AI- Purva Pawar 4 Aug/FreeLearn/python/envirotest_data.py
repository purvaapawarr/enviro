#!/usr/bin/env python3
"""
Pre-scraped data from EnviroTest Construct website
This contains the essential information about their services and capabilities
"""

ENVIROTEST_DATA = {
    "services": {
        "phase_i_esa": {
            "title": "Phase I Environmental Site Assessment",
            "content": """A Phase I Environmental Site Assessment (ESA) is a comprehensive evaluation of a property's environmental condition conducted according to ASTM E1527 standards. EnviroTest Construct's Phase I ESA services include:

• Historical research and records review
• Site reconnaissance and visual inspection
• Interviews with property owners and occupants
• Identification of Recognized Environmental Conditions (RECs)
• Comprehensive reporting with recommendations

This assessment helps identify potential environmental liabilities before property transactions and is often required by lenders and regulatory agencies. If environmental concerns are identified, we can recommend appropriate Phase II investigation procedures.""",
            "url": "https://envirotestconstruct.com/site-assessment-contamination-detection/"
        },
        "air_quality": {
            "title": "Air Quality Testing Services",
            "content": """EnviroTest Construct offers comprehensive air quality testing services including:

• Indoor Air Quality (IAQ) assessments for commercial and residential buildings
• Testing for volatile organic compounds (VOCs), particulates, and humidity levels
• HVAC system performance evaluation and contamination assessment
• Post-remediation verification testing
• Compliance testing for regulatory requirements
• Air quality monitoring stations (AQMS) for continuous monitoring
• Stack emissions testing equipment for industrial facilities

Our laboratory uses state-of-the-art equipment and follows EPA-approved methods to ensure accurate results. We provide detailed reports with recommendations for improving indoor air quality and maintaining healthy environments.""",
            "url": "https://envirotestconstruct.com/air-quality-monitoring-stations-aqms/"
        },
        "soil_testing": {
            "title": "Soil and Groundwater Testing",
            "content": """EnviroTest Construct provides extensive soil and groundwater testing services including:

• Phase II Environmental Site Assessments (ESAs)
• Soil contamination analysis for petroleum products, heavy metals, and chemicals
• Groundwater monitoring and analysis
• Pre-construction soil testing
• Agricultural soil analysis
• Remediation monitoring and verification
• Soil sampling and analysis kits for field collection
• Ground penetrating radar (GPR) for subsurface investigation

Our certified laboratory follows EPA and state-approved analytical methods. We offer rapid turnaround times and comprehensive reporting to support environmental compliance and remediation projects.""",
            "url": "https://envirotestconstruct.com/soil-sampling-and-analysis-kits/"
        },
        "water_testing": {
            "title": "Water Quality Testing",
            "content": """EnviroTest Construct offers comprehensive water testing services including:

• Drinking water quality analysis
• Groundwater monitoring and assessment
• Wastewater analysis and compliance testing
• Well water testing for private wells
• Surface water quality assessment
• Industrial discharge monitoring
• Soil and water contamination sampling kits

Our NELAP-accredited laboratory uses EPA-approved methods and provides accurate, reliable results with fast turnaround times. We support both regulatory compliance and health protection objectives.""",
            "url": "https://envirotestconstruct.com/soil-and-water-contamination-sampling-kits/"
        },
        "asbestos_mold": {
            "title": "Asbestos and Mold Testing",
            "content": """EnviroTest Construct provides professional asbestos and mold testing services including:

• Asbestos surveys and bulk material analysis
• Air sampling for asbestos fibers
• Mold inspection and air quality testing
• Post-remediation clearance testing
• HVAC system contamination assessment
• Building material analysis
• Thermal imaging cameras for moisture detection

Our certified professionals follow AHERA, OSHA, and EPA protocols to ensure accurate identification and assessment. We provide detailed reports and recommendations for safe remediation practices.""",
            "url": "https://envirotestconstruct.com/thermal-imaging-cameras/"
        },
        "analytical_equipment": {
            "title": "Advanced Analytical Equipment",
            "content": """EnviroTest Construct utilizes state-of-the-art analytical equipment including:

• Gas Chromatography-Mass Spectrometry (GC-MS) for organic compound analysis
• Inductively Coupled Plasma-Mass Spectrometry (ICP-MS) for metal analysis
• Vapor intrusion monitoring tools for subsurface contamination assessment
• Environmental monitoring and sampling technologies
• Indoor air quality (IAQ) monitors for real-time measurements
• Noise and vibration monitoring systems

Our advanced instrumentation ensures accurate, reliable results for all environmental testing needs.""",
            "url": "https://envirotestconstruct.com/gas-chromatography-mass-spectrometry-gc-ms/"
        },
        "green_building": {
            "title": "Green Building and Compliance",
            "content": """EnviroTest Construct supports green building initiatives with:

• LEED and BREEAM certification monitoring tools
• Building energy modeling software for efficiency assessments
• Carbon footprint calculators for sustainability reporting
• Green building compliance technologies
• Energy performance monitoring and verification
• Sustainable construction material testing

We help buildings achieve and maintain green certifications while ensuring environmental compliance and optimal energy performance.""",
            "url": "https://envirotestconstruct.com/green-building-compliance-technologies/"
        },
        "meteorological": {
            "title": "Meteorological and Environmental Monitoring",
            "content": """EnviroTest Construct provides meteorological sensors and environmental monitoring solutions:

• Weather stations and meteorological sensors for microclimate assessment
• Air quality monitoring stations for continuous atmospheric monitoring
• Stack emissions testing equipment for industrial compliance
• Environmental data logging and reporting systems
• Remote monitoring capabilities with real-time data access

Our monitoring solutions support regulatory compliance, research projects, and environmental impact assessments.""",
            "url": "https://envirotestconstruct.com/meteorological-sensors/"
        }
    },
    "company_info": {
        "name": "EnviroTest Construct",
        "specialization": "Environmental testing, monitoring, and consulting services",
        "certifications": ["NELAP-accredited laboratory", "AHERA certified", "EPA approved methods"],
        "target_audience": "Technical professionals, environmental consultants, regulatory agencies",
        "location": "Professional environmental testing company",
        "website": "https://envirotestconstruct.com"
    }
}

# Keywords mapping for better search
KEYWORDS_MAP = {
    "phase i": "phase_i_esa",
    "phase 1": "phase_i_esa", 
    "esa": "phase_i_esa",
    "site assessment": "phase_i_esa",
    "air quality": "air_quality",
    "iaq": "air_quality",
    "indoor air": "air_quality",
    "voc": "air_quality",
    "hvac": "air_quality",
    "soil": "soil_testing",
    "groundwater": "soil_testing",
    "contamination": "soil_testing",
    "phase ii": "soil_testing",
    "phase 2": "soil_testing",
    "gpr": "soil_testing",
    "water": "water_testing",
    "drinking water": "water_testing",
    "well water": "water_testing",
    "wastewater": "water_testing",
    "asbestos": "asbestos_mold",
    "mold": "asbestos_mold",
    "remediation": "asbestos_mold",
    "gc-ms": "analytical_equipment",
    "icp-ms": "analytical_equipment",
    "mass spectrometry": "analytical_equipment",
    "chromatography": "analytical_equipment",
    "leed": "green_building",
    "breeam": "green_building",
    "green building": "green_building",
    "carbon footprint": "green_building",
    "energy": "green_building",
    "meteorological": "meteorological",
    "weather": "meteorological",
    "emissions": "meteorological",
    "monitoring": "meteorological"
}