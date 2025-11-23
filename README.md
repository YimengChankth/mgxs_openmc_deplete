# mgxs_openmc_deplete
A python based wrapper to setup depletion for mgxs-openmc for proof of concept testing of the lumped fission product model. No edit of the openmc code needed.

Advised to install this in the same conda environment as your OpenMC installation.
Also advised to setup in developer mode for easy debugging.

Install by running 
```
pip3 install -e .
```

This is a very simple python wrapper to facilitate a depletion calculation in multi-group mode. 

Assume that the user is familiar with openmc in multigroup mode and how to setup geometry/ boundary conditions etc. 


