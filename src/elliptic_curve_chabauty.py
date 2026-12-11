


class EllipticCurveChabauty:

    def __init__(self, E, phi):
        self.E = E
        self.phi = phi
        self._K = E.base_field()

    def __repr__(self) -> str:
        return f"Elliptic Curve Chabauty class for {self.E} for the map {self.phi}"

    def _determine_chabauty_primes(self, chabauty_primes_bound=50):
        return [3, 5]

    def _compute_uniformize(self, P):
        pass

    def _residue_disk_computation(self):
        tP = self._compute_uniformize()
        pass

    def _mordell_weil_sieve(self):
        pass

    def solve(self, chabauty_primes_bound=50):
        """
        This function applies Elliptic Curve Chabauty method in order to compute the points P on E over K
        such that phi(P) lies in Q.

        :return: List of points P on E over K
        """
        chabauty_primes = self._determine_chabauty_primes(chabauty_primes_bound=chabauty_primes_bound)
        self._residue_disk_computation()

