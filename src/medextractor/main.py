from transformers import AutoModel

model = AutoModel.from_pretrained("lion-ai/medextractor-liquid", trust_remote_code=True)  # add .to("cuda") for speed

note = ("A 67-year-old woman was admitted on 03/12/2025 with shortness of breath. Her mother had breast cancer. "
        "Medications: metformin 850 mg twice daily, ramipril 5 mg in the morning. Atorvastatin was stopped because of muscle pain.")
fields = [
    ("age", "number", "patient age in years"),
    ("admission_date", "date", "date of admission"),
    ("current_drugs", "list[text]", "drugs the patient takes now"),
    ("stopped_drugs", "list[text]", "discontinued drugs"),
    ("ramipril_dose", "text", "dose of ramipril"),
    ("cancer", "text", "cancer of the patient (not relatives)"),
]
print(model.extract(note, fields))
# {"age": "67", "admission_date": "03/12/2025", "current_drugs": ["metformin", "ramipril"], "stopped_drugs": ["Atorvastatin"], "ramipril_dose": "5 mg", "cancer": null}
