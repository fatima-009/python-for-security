# Dictionaries in Python


## 1. What is a dictionary?

A **dictionary** stores **key-value pairs**. You use a **key** to find its **value**, like looking up a word in a real dictionary. Use one when you need to link values to unique keys, find a value fast by its key, or represent structured data.

---

## 2. Syntax

```python
dictionary = {
    key1: value1,
    key2: value2
}
```

- Curly braces `{}` hold the pairs, and each pair is `key: value`.
- Pairs are separated by **commas** (none after the last one).
- Each **key must be unique**. Strings are the most common keys. Numbers and tuples also work.
- **Values** can repeat and can be **any data type**.
- Dictionaries **keep the order** in which items were inserted (Python 3.7 and newer).

---

## 3. Creating a dictionary

```python
scan = {
    'host': '192.168.1.10',
    'port': 443,
    'latency_ms': 12.5,
    'services': ['https', 'ssh']
}
```

This has four key-value pairs. The value of `services` is a list.

### The `dict()` constructor

`dict()` builds a dictionary from a **list of tuples**. Each tuple is `(key, value)`.

```python
scan = dict([('host', '192.168.1.10'), ('port', 443), ('latency_ms', 12.5), ('services', ['https', 'ssh'])])
```

This gives the same dictionary as above.

### Key rules (extras)

- A **repeated key** keeps only the **last** value:

```python
print({'a': 1, 'b': 1, 'a': 2})    # {'a': 2, 'b': 1}
```

- Keys must be **immutable**. A list cannot be a key:

```python
{[1]: 'x'}
# TypeError: unhashable type: 'list'
```

---

## 4. Accessing values

Use **bracket notation** with the key.

```python
print(scan['host'])        # 192.168.1.10
```

A key that does not exist raises a `KeyError`:

```python
scan['os']
# KeyError: 'os'
```

---

## 5. Updating and adding values

Assign a new value to a key. If the key **does not exist**, a **new pair is created**.

```python
scan['host'] = '10.0.0.5'
print(scan['host'])        # 10.0.0.5

scan['status'] = 'open'    # new key
```

---

## 6. Dictionary methods

### `get()`

`get(key, default)` is like bracket notation, but it **does not raise an error** if the key is missing. It returns the default instead (or `None` if no default is given).

```python
print(scan.get('services', []))     # ['https', 'ssh']
print(scan.get('os', 'unknown'))    # unknown
print(scan.get('os'))               # None
```

### `keys()`, `values()` and `items()`

They return **view objects** that show the content **without making a copy**.

```python
print(scan.keys())
# dict_keys(['host', 'port', 'latency_ms', 'services', 'status'])

print(scan.values())
# dict_values(['10.0.0.5', 443, 12.5, ['https', 'ssh'], 'open'])

print(scan.items())
# dict_items([('host', '10.0.0.5'), ('port', 443), ('latency_ms', 12.5), ('services', ['https', 'ssh']), ('status', 'open')])
```

Because a view is not a copy, it **updates automatically** when the dictionary changes:

```python
view = scan.keys()
scan['os'] = 'linux'
print(view)
# dict_keys(['host', 'port', 'latency_ms', 'services', 'status', 'os'])
```

### `pop()`

`pop(key, default)` **removes** the pair and **returns its value**. If the key is missing, it returns the default. With no default, it raises a `KeyError`.

```python
print(scan.pop('latency_ms', 0))    # 12.5
print(scan.pop('nothing', 0))       # 0

scan.pop('nothing')
# KeyError: 'nothing'
```

### `popitem()`

Removes the **last inserted** pair and returns it as a tuple (Python 3.7+).

```python
print(scan.popitem())    # ('os', 'linux')
```

### `update()`

`update()` adds the pairs of another dictionary. **Common keys are overwritten**, and new keys are added.

```python
scan.update({'port': 8443, 'timeout': 30})
print(scan)
# {'host': '10.0.0.5', 'port': 8443, 'services': ['https', 'ssh'], 'status': 'open', 'timeout': 30}
```

`port` already existed, so it changed to `8443`. `timeout` was new, so it was added.

### `clear()`

Removes **all** pairs.

```python
scan.clear()
print(scan)    # {}
```

---

## 7. Extras

```python
info = {'x': 1, 'y': 2}

print('x' in info)     # True   (checks keys, not values)
print(1 in info)       # False
print(len(info))       # 2

del info['x']
print(info)            # {'y': 2}
```

---

## 8. Summary table

| Task | Syntax | Notes |
|------|--------|-------|
| Create | `{'a': 1}` or `dict([('a', 1)])` | Keys must be unique |
| Access | `d['a']` | `KeyError` if missing |
| Safe access | `d.get('a', default)` | No error |
| Add or update | `d['a'] = 5` | Creates the key if new |
| All keys | `d.keys()` | View object |
| All values | `d.values()` | View object |
| All pairs | `d.items()` | View of `(key, value)` tuples |
| Remove by key | `d.pop('a', default)` | Returns the value |
| Remove the last pair | `d.popitem()` | Returns a tuple |
| Merge | `d.update(other)` | Overwrites common keys |
| Remove everything | `d.clear()` | Leaves `{}` |

---

## 9. Why this matters in cybersecurity

- **Structured records**, such as a scan result with host, port and status.
- **Fast lookups**, such as a port number mapped to a service name.
- **Counting** things, such as failed logins per IP address.
- **Safe reading** of data with `get()` when a field may be missing.
- Working with **JSON data** from APIs, which looks just like a dictionary.