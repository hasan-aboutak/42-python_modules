'''************************************************************************* */
/*                                                                           */
/*                                                       :::      ::::::::   */
/*   ft_harvest_total.py                                :+:      :+:    :+:  */
/*                                                    +:+ +:+         +:+    */
/*   By: habou-ta <habou-ta@student.42warsaw.pl>    +#+  +:+       +#+       */
/*                                                +#+#+#+#+#+   +#+          */
/*   Created: 2026/03/12 20:17:00 by habou-ta          #+#    #+#            */
/*   Updated: 2026/03/12 20:17:00 by habou-ta         ###   ########.fr      */
/*                                                                           */
/* ************************************************************************ '''


def ft_harvest_total():
    day1 = int(input("Day 1 harvest: "))
    day2 = int(input("Day 2 harvest: "))
    day3 = int(input("Day 3 harvest: "))

    total_harvest = day1 + day2 + day3
    print(f"Total harvest: {total_harvest}")
