---
language: en
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Full API Manual

[Back to the Full API page](https://coolcode.ai/productos/fullapi?culture=en)

Full API provides HTTP access to SQL Server tables with permissions by application, role, schema, and table. For your first test, use test data and start with read-only access.

1. In the administration panel, register the SQL Server connection and the application that will use it.
2. Select the schema and table. Set the test role to have read permission and assign that role to the application.
3. Use the authentication mechanism specified in the portal and request a small page of results.
4. Check that you can read the authorized table and that the application's permissions match the panel configuration. Review pagination before using access with larger datasets.

The CoolCode page indicates preview availability.
