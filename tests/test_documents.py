def test_get_document_not_found(client):
  response = client.get("/documents/999")
  assert response.status_code == 404

def test_upload_and_get_document(client):
  response = client.post(
    "/documents",
    data={"title": "Mi PDF"},
    files={"file": ("a.pdf", b"%PDF-1.4 test", "application/pdf")},
  )
  assert response.status_code == 201
  doc_id = response.json()["data"]["id"]
  response = client.get(f"/documents/{doc_id}")
  assert response.json()["data"]["title"] == "Mi PDF"
