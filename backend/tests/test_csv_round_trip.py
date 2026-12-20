import codecs
import csv
import io

import pytest

from app.services.exports import (
    DISCOVERY_AUDIT_HEADERS,
    TRACKER_HEADERS,
    export_applications_csv,
    export_discovery_csv,
)


@pytest.mark.parametrize(
    ("export_csv", "headers"),
    [
        pytest.param(export_applications_csv, TRACKER_HEADERS, id="tracker"),
        pytest.param(export_discovery_csv, DISCOVERY_AUDIT_HEADERS, id="discovery"),
    ],
)
def test_csv_preserves_unicode_and_quoted_fields(export_csv, headers):
    row = [f"field-{index}" for index in range(len(headers))]
    role = headers.index("Role Extracted")
    row[role] = 'مهندس بيانات, "Analytics"\nفريق البحث'
    row[role + 1] = "Example Country"

    payload = export_csv([row.copy()])

    assert payload.startswith(codecs.BOM_UTF8)
    reader = csv.reader(io.StringIO(payload.decode("utf-8-sig"), newline=""))
    assert next(reader) == headers
    assert list(reader) == [row]
