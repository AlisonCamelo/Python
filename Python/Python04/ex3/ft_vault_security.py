#!/usr/bin/env python3


def secure_archive(filename: str,
                   action: str = 'read',
                   content: str = '') -> tuple[bool, str]:
    try:
        if action == 'read':
            with open(filename, 'r') as f:
                data = f.read()
                return (True, data)
        elif action == 'write':
            with open(filename, 'w') as f:
                f.write(content)
                return (True, 'Content successfully written to file')
        else:
            return (False, "Invalid action specified")
    except Exception as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===")
    print("")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive('/not/existing/file', 'read'))
    print("")
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive('/etc/master.passwd', 'read'))
    print("")
    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive('ancient_fragment.txt', 'read'))
    print("")
    print("Using 'secure_archive' to write previous content to a new file:")
    success, fragment_content = secure_archive('ancient_fragment.txt', 'read')
    if success:
        print(secure_archive('new_vault_fragment.txt', 'write',
              fragment_content))
    else:
        print(secure_archive('new_vault_fragment.txt', 'write',
              "Fallback content"))


if __name__ == '__main__':
    main()
