import json
import os

class AgribotStitcher:
    def __init__(self, student_id, crop_type, farm_size):
        self.student_id = student_id
        self.crop_type = crop_type  # e.g., Rice, Turmeric
        self.farm_size = farm_size  # e.g., "Small-hold", "Industrial"
        
        # LAYER 1: Engineering Constraints
        self.engineering_standards = (
            "- Use Low-Power Wide-Area Network (LPWAN) protocols.\n"
            "- Design for IP67 dust/water resistance.\n"
            "- Implement fail-safe manual overrides for irrigation."
        )
        
        # LAYER 2: Hardware Logs (The "Evolutionary" Memory)
        self.component_inventory = "No sensors selected."
        self.interaction_history = []
        self.cycle_count = 0
        self.summary_threshold = 4 # Shorter trigger for faster hardware iteration

        # Geospatial Infrastructure Constraints
        self.regional_specs = {
            "Coimbatore": "Unstable power grid; prioritize solar-battery hybrid systems.",
            "Pollachi": "High humidity; focus on anti-corrosion materials for sensors.",
            "Salem": "Rocky soil profile; require specialized soil moisture probe housing."
        }

    def _inject_infrastructure_data(self, location):
        return self.regional_specs.get(location, "General rural power/weather specs.")

    def _compress_history(self):
        print("\n[STITCHER] Condensing Hardware Decisions...")
        # Summarizes the latest hardware choice to keep the token count low
        last_msg = self.interaction_history[-1]
        self.component_inventory = f"Confirmed Hardware: {last_msg[-40:]}"
        self.interaction_history = [] 

    def construct_payload(self, location, user_input):
        self.cycle_count += 1
        if self.cycle_count > self.summary_threshold:
            self._compress_history()
            self.cycle_count = 1

        self.interaction_history.append(f"Student Query: {user_input}")

        # The "Stitch" - assembling the multi-layered prompt
        prompt = f"""
### SYSTEM: AGRI-TECH FRAMEWORK
{self.engineering_standards}

### PROJECT DATA
Crop: {self.crop_type} | Farm Scale: {self.farm_size}
Current Hardware Stack: {self.component_inventory}

### INFRASTRUCTURE ALERT (Location: {location})
{self._inject_infrastructure_data(location)}

### RECENT LOGS
{" | ".join(self.interaction_history)}

### USER TASK
{user_input}
"""
        return prompt

    def persist_to_disk(self):
        filename = f"farm_bot_{self.student_id}.json"
        payload = {
            "id": self.student_id,
            "crop": self.crop_type,
            "size": self.farm_size,
            "inventory": self.component_inventory,
            "count": self.cycle_count
        }
        with open(filename, 'w') as f:
            json.dump(payload, f, indent=4)

    @classmethod
    def recover_from_disk(cls, student_id):
        filename = f"farm_bot_{student_id}.json"
        if not os.path.exists(filename):
            return None
        with open(filename, 'r') as f:
            d = json.load(f)
        obj = cls(d['id'], d['crop'], d['size'])
        obj.component_inventory = d['inventory']
        obj.cycle_count = d['count']
        return obj