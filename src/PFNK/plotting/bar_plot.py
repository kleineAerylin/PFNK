import numpy as np
import matplotlib.pyplot as plt

from typing import Self
from numpy.typing import NDArray

from ..fitting.hist_fitting_container import HistFittingContainer


class BarPlot:
    """
    PlotTask of a Bar Plot
    """
    
    def __init__(self, label: str, x_data: NDArray, height_data: NDArray,
                 width: float = 1, face_color: str = None, edge_color: str = None,
                 force_lims: bool = True) -> None:
        self.label = label
        self.x_data = x_data
        self.height_data = height_data
        self.width = width
        self.face_color = face_color
        self.edge_color = edge_color
        self.force_lims = force_lims
    
    
    def __mul__(self, other: float) -> Self:
        new_height_data = self.height_data * other
        return self.__class__(self.label, self.x_data, new_height_data, self.width,
                                   self.face_color, self.edge_color, self.force_lims)
    
    def __rmul__(self, other: float) -> Self:
        return self.__mul__(other)


    def plot(self) -> None:
        edge_color = self.face_color if self.edge_color == None else self.edge_color
        plt.bar(self.x_data, self.height_data, self.width, facecolor=self.face_color, edgecolor=edge_color,
                label=self.label, align='edge')
    
    def has_no_color(self) -> bool:
        return self.face_color == None and self.edge_color == None
    
    def set_color(self, color: str | None) -> None:
        self.face_color = color
    
    def do_xy_lims(self) -> None:
        if self.force_lims:
            plt.ylim(0, max(self.height_data) * 1.2)
            plt.xlim(min(self.x_data), max(self.x_data))
    
    def change_width(self, width: float) -> Self:
        self.width = width
        return self
    
    def to_HistFittingContainer(self, axislabels: tuple[str|None, str|None] = (None, None), bin_edges: NDArray|None = None) -> HistFittingContainer:
        steps = np.diff(self.x_data)
        if bin_edges is None:
            if not np.allclose(steps, step := steps[0]):
                raise ValueError("bin sizes aren't uniform. Cant predict bin edges")
            bin_edges = np.arange(self.x_data[0]-0.5*step, self.x_data[-1]+step, step = step)
        if bin_edges is None:
            raise ValueError("Guessing bin edges failed")
        return HistFittingContainer.from_arrays(bin_edges, self.height_data, self.label, axislabels)


    @classmethod
    def from_csv(cls, file_identifier: str, label: str = None, x_row: int = 0, y_row: int = 1, skip_header: int = 1, 
                 filetype_identifier: str = "csv", face_color: str = None, edge_color: str = None) -> Self:
        if not label:
            label = file_identifier
        file_data = np.genfromtxt("data/" + file_identifier + "." + filetype_identifier,
                                  delimiter=",", skip_header=skip_header)
        x_data = file_data[:, x_row]
        y_data = file_data[:, y_row]
        
        width = np.diff(x_data).max()
        
        return cls(label, x_data, y_data, face_color=face_color, edge_color=edge_color, width=width)
    
    @classmethod
    def from_HistFittingContainer(cls, container: HistFittingContainer, width: float = 1) -> Self:
        label = "histogramm data" if container.label == None else container.label
        return cls(label, container.bin_mids, container.heights, width=width)