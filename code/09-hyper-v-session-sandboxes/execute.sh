POOL="https://<REGION>.dynamicsessions.io/subscriptions/<SUB>/resourceGroups/<RG>/sessionPools/<POOL>"
TOKEN=$(az account get-access-token --resource https://dynamicsessions.io --query accessToken -o tsv)

curl -X POST "$POOL/executions?api-version=2025-10-02-preview&identifier=user-42" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"properties": {"codeInputType": "inline",
                      "executionType": "synchronous",
                      "code": "print(sum(range(10)))"}}'
