
import cadquery as cq
from ocp_vscode import show

def main():
    show(cq.Workplane().box(100, 100, 100))


if __name__ == "__main__":
    main()
