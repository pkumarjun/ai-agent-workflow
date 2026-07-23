# python config/models/groq/find_and_list_free_models.py

import subprocess

list_free_models_script = "config/models/groq/list_free_models.py"
check_models_health_script = "config/models/groq/check_models_health.py"
subprocess.run(["python3", list_free_models_script])
subprocess.run(["python3", check_models_health_script])