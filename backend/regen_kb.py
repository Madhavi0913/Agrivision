import json
import os

kb = {
  "Tomato_Early_blight": {
    "disease_name": "Tomato Early Blight",
    "severity": "High",
    "treatments": ["Remove infected leaves immediately.", "Avoid overhead irrigation."],
    "organic_methods": ["Spray with a mixture of compost tea.", "Use biological fungidice (Bacillus subtilis)."],
    "chemical_treatments": ["Apply fungicides with Chlorothalonil or Mancozeb.", "Use systemic Copper-based sprays every 7-10 days."]
  },
  "Tomato_Late_blight": {
    "disease_name": "Tomato Late Blight",
    "severity": "Critical",
    "treatments": ["Destroy infected plant matter to prevent spore spreading.", "Improve air circulation."],
    "organic_methods": ["Use copper sprays restrictively under local limits.", "Plant resistant varieties."],
    "chemical_treatments": ["Apply protectant fungicides like Propamocarb hydrochloride or Cymoxanil immediately."]
  },
  "Potato___Early_blight": {
    "disease_name": "Potato Early Blight",
    "severity": "High",
    "treatments": ["Ensure proper crop rotation (3-4 years).", "Maintain optimal plant vigor with balanced fertilizer."],
    "organic_methods": ["Apply Neem oil extract.", "Remove weeds from the solanaceous family."],
    "chemical_treatments": ["Spray Chlorothalonil or Azoxystrobin based fungicides."]
  },
  "Potato___Late_blight": {
    "disease_name": "Potato Late Blight",
    "severity": "Critical",
    "treatments": ["Harvest early if infection is severe.", "Destroy heavily blighted plants."],
    "organic_methods": ["Ensure excellent soil drainage.", "Use Bordo mixture (Copper sulfate and lime)."],
    "chemical_treatments": ["Apply highly effective translaminar fungicides like Dimethomorph or Metalaxyl-M."]
  },
  "Tomato_healthy": {
    "disease_name": "Healthy Tomato",
    "severity": "None",
    "treatments": ["No treatments required. Keep up the good work!"],
    "organic_methods": ["Maintain regular watering and fertilization.", "Mychorrizal fungi injections for root health."],
    "chemical_treatments": ["None required."]
  },
  "Potato___healthy": {
    "disease_name": "Healthy Potato",
    "severity": "None",
    "treatments": ["No treatments required."],
    "organic_methods": ["Maintain consistent soil moisture to prevent scab.", "Crop rotation for natural soil health."],
    "chemical_treatments": ["None required."]
  },
  "Pepper__bell___Bacterial_spot": {
    "disease_name": "Pepper Bacterial Spot",
    "severity": "High",
    "treatments": ["Avoid overhead watering.", "Disinfect pruning tools."],
    "organic_methods": ["Use disease-free, certified seeds.", "Spray Bacillus-based biological bactericides."],
    "chemical_treatments": ["Apply Copper hydroxide mixed with Mancozeb for superior bacterial control.", "Streptomycin agricultural sprays if legally permitted."]
  },
  "Pepper__bell___healthy": {
    "disease_name": "Healthy Pepper",
    "severity": "None",
    "treatments": ["No treatments required."],
    "organic_methods": ["Maintain high organic matter in soil.", "Companion plant with basil."],
    "chemical_treatments": ["None required."]
  },
  "Tomato_Bacterial_spot": {
    "disease_name": "Tomato Bacterial Spot",
    "severity": "High",
    "treatments": ["Do not work with plants when they are wet.", "Rogue heavily infected plants."],
    "organic_methods": ["Ensure wide spacing for maximum airflow.", "Use copper soaps."],
    "chemical_treatments": ["Spray fixed Copper formulas (Copper Oxychloride) combined with Mancozeb."]
  },
  "Tomato_Leaf_Mold": {
    "disease_name": "Tomato Leaf Mold",
    "severity": "Medium",
    "treatments": ["Reduce tunnel/greenhouse humidity below 85%.", "Prune lower leaves."],
    "organic_methods": ["Increase ventilation and stake plants.", "Use beneficial microbial sprays."],
    "chemical_treatments": ["Apply fungicides containing Difenoconazole or Cyproconazole at the first sign of disease."]
  },
  "Tomato_Septoria_leaf_spot": {
    "disease_name": "Tomato Septoria Leaf Spot",
    "severity": "High",
    "treatments": ["Remove diseased leaves before spores drop.", "Sanitize all gardening equipment."],
    "organic_methods": ["Mulch around the base of the plant to prevent soil splashing.", "Neem oil applications."],
    "chemical_treatments": ["Apply Chlorothalonil or Mancozeb weekly during humid conditions."]
  },
  "Tomato_Spider_mites_Two_spotted_spider_mite": {
    "disease_name": "Two-Spotted Spider Mite",
    "severity": "High",
    "treatments": ["Heavy water spraying on leaves to dislodge webs.", "Reduce dust around the field."],
    "organic_methods": ["Introduce predatory insects like ladybugs or predatory mites (Phytoseiulus persimilis).", "Spray Horticultural oils or Insecticidal soap."],
    "chemical_treatments": ["Apply specific Acaricides/Miticides containing Abamectin, Spiromesifen, or Bifenazate. Avoid broad-spectrum insecticides."]
  },
  "Tomato__Target_Spot": {
    "disease_name": "Tomato Target Spot",
    "severity": "Medium",
    "treatments": ["Improve air circulation.", "Remove crop debris after harvest."],
    "organic_methods": ["Ensure adequate nutrition and potassium levels to boost plant immunity.", "Trichoderma harzianum soil applications."],
    "chemical_treatments": ["Apply broad-spectrum systemic fungicides such as Azoxystrobin or Pyraclostrobin."]
  },
  "Tomato__Tomato_YellowLeaf__Curl_Virus": {
    "disease_name": "Tomato Yellow Leaf Curl Virus",
    "severity": "Critical",
    "treatments": ["Rogue and destroy infected plants immediately.", "Control the whitefly vector population aggressively."],
    "organic_methods": ["Use ultraviolet reflective mulches to repel whiteflies.", "Deploy yellow sticky traps in high density."],
    "chemical_treatments": ["Apply systemic insecticides targeting whiteflies (e.g., Imidacloprid, Thiamethoxam). No chemical cures the virus itself."]
  },
  "Tomato__Tomato_mosaic_virus": {
    "disease_name": "Tomato Mosaic Virus",
    "severity": "Critical",
    "treatments": ["Destroy infected plants (do not compost).", "Enforce strict hygiene protocols for workers."],
    "organic_methods": ["Disinfect hands and tools frequently.", "Soak seeds in 10% TSP (Trisodium phosphate) before planting."],
    "chemical_treatments": ["No chemical treatment or fungicide exists for viral infections. Focus entirely on vector control and sanitation."]
  },
  "Unknown": {
    "disease_name": "Unknown or Unrecognized",
    "severity": "Unknown",
    "treatments": ["Please consult an agricultural extension or agronomist."],
    "organic_methods": ["N/A"],
    "chemical_treatments": ["Do not apply chemicals without a confirmed diagnosis."]
  }
}

os.makedirs("d:\\Antigravity capstone\\backend\\data", exist_ok=True)
with open("d:\\Antigravity capstone\\backend\\data\\knowledge_base.json", "w") as f:
    json.dump(kb, f, indent=2)
