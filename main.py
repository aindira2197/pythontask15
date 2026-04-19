class PatchSystem:
    def __init__(self):
        self.patches = []

    def create_patch(self, name, description):
        patch = {'name': name, 'description': description, 'applied': False}
        self.patches.append(patch)

    def apply_patch(self, name):
        for patch in self.patches:
            if patch['name'] == name:
                if not patch['applied']:
                    patch['applied'] = True
                    print(f"Patch {name} applied successfully")
                else:
                    print(f"Patch {name} is already applied")
                return
        print(f"Patch {name} not found")

    def revert_patch(self, name):
        for patch in self.patches:
            if patch['name'] == name:
                if patch['applied']:
                    patch['applied'] = False
                    print(f"Patch {name} reverted successfully")
                else:
                    print(f"Patch {name} is not applied")
                return
        print(f"Patch {name} not found")

    def list_patches(self):
        print("Patches:")
        for patch in self.patches:
            status = "Applied" if patch['applied'] else "Not Applied"
            print(f"{patch['name']}: {status}")


class Patch:
    def __init__(self, name, description):
        self.name = name
        self.description = description


def main():
    patch_system = PatchSystem()

    while True:
        print("\n1. Create patch")
        print("2. Apply patch")
        print("3. Revert patch")
        print("4. List patches")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter patch name: ")
            description = input("Enter patch description: ")
            patch_system.create_patch(name, description)
        elif choice == "2":
            name = input("Enter patch name: ")
            patch_system.apply_patch(name)
        elif choice == "3":
            name = input("Enter patch name: ")
            patch_system.revert_patch(name)
        elif choice == "4":
            patch_system.list_patches()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()