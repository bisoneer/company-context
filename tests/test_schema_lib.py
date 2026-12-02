from jsonschema import Draft202012Validator

from tools.schema_lib import load_schemas, schema_paths

S = load_schemas()


def test_every_schema_is_a_valid_draft_2020_12_schema():
    for name, schema in S.items():
        Draft202012Validator.check_schema(schema)


def test_schema_paths_flatten_nested_objects_and_arrays():
    paths = schema_paths(S["persona"])
    assert "persona.name" in paths
    assert "persona.titles[]" in paths
    assert "persona.objections[].response" in paths
    assert "persona.messaging.angle" in paths


def test_every_x_ref_points_at_a_real_entity():
    def refs(node):
        if isinstance(node, dict):
            if "x-ref" in node:
                yield node["x-ref"]
            for v in node.values():
                yield from refs(v)
        elif isinstance(node, list):
            for v in node:
                yield from refs(v)
    for schema in S.values():
        for target in refs(schema):
            assert target in S, target


def test_every_entity_declares_its_folder():
    for schema in S.values():
        assert schema["x-dir"]
