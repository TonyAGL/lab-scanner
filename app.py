from flask import Flask, render_template
import subprocess
import xml.etree.ElementTree as ET

app = Flask(__name__)

# Replace this with the approved lab host provided by your instructor.
LAB_TARGET = "<lab-host>"

@app.route("/")
def home():
    return render_template("index.html", target=LAB_TARGET)

@app.route("/scan", methods=["POST"])
def scan():
    command = [
        "nmap", "-sT", "-T2",
        "--top-ports", "100",
        "-oX", "-",
        LAB_TARGET
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=120,
            check=False
        )

        root = ET.fromstring(result.stdout)
        ports = []

        for port in root.findall(".//port"):
            state = port.find("state")
            service = port.find("service")

            if state is not None and state.get("state") == "open":
                ports.append({
                    "port": port.get("portid"),
                    "protocol": port.get("protocol"),
                    "service": service.get("name") if service is not None else "unknown"
                })

        return render_template(
            "index.html",
            target=LAB_TARGET,
            ports=ports,
            status="Scan completed"
        )

    except Exception as error:
        return render_template(
            "index.html",
            target=LAB_TARGET,
            ports=[],
            status=f"Scan error: {error}"
        )

if __name__ == "__main__":
    app.run(debug=True)
