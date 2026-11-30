# IDS.ELEXAI.XmlPythonScripts

This folder contains Python helper scripts used in the example workflows of this repository. They complement the .NET tools `shake` and `xml2td`.

## `split_xml_dictionary2entries.py`

Splits a dictionary XML file into separate XML files, with one match from an XPath expression per output file.

```text
python split_xml_dictionary2entries.py <xml-file> <xpath> <output-folder>
```

### Parameters

| Parameter | Description |
| --- | --- |
| `xml-file` | XML dictionary file to read. |
| `xpath` | XPath expression that selects the nodes to extract, for example `//entry`. |
| `output-folder` | Directory in which individual XML files are written. |

The output files are named `entry_001.xml`, `entry_002.xml`, and so on. The script requires `lxml`:

```text
pip install lxml
```

Example:

```text
python split_xml_dictionary2entries.py 01-HOLDOUT/train/neo_lr.xml "//entry" 02-SPLITED/train
```

## `remove_useless_trainingdata.py`

Checks generated chat-style JSON training data and removes unusable files. The script expects a directory containing immediate subfolders. In each subfolder, it searches exactly one level deeper for a folder named `prompts`, and processes only the JSON files directly inside that folder.

```text
python remove_useless_trainingdata.py <path>
```

### Parameter

| Parameter | Description |
| --- | --- |
| `path` | Directory whose immediate subfolders are inspected for a `prompts` folder. |

A JSON file is deleted when:

- a message has no role or an empty/whitespace-only role;
- a `user` or `assistant` message has no content or an empty/whitespace-only content.

The JSON format is expected to contain an OpenAI-style `messages` array:

```json
{
  "messages": [
    { "role": "user", "content": "Write a definition." },
    { "role": "assistant", "content": "A definition." }
  ]
}
```

Malformed JSON files are reported and left unchanged. The script prints the number of checked and deleted files after processing.

Example:

```text
python remove_useless_trainingdata.py ExampleData/Lex0_IDS_NEO/03-TASKS
```
